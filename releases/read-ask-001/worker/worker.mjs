import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { WebStandardStreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/webStandardStreamableHttp.js";
import { z } from "zod";
import corpus from "./published-corpus.json";

const tagSchema = z.string().trim().max(257).transform((tag) => tag.replace(/^#/, ""))
  .refine((tag) => tag.length > 0 && !/[#\s]/u.test(tag), "Supply one published tag.");

const byTag = new Map();
for (const { title, url, tags } of corpus.documents) {
  for (const tag of new Set(tags)) {
    const matches = byTag.get(tag) ?? [];
    matches.push({ title, url, matched_tag: tag });
    byTag.set(tag, matches);
  }
}


const holdKeySchema = z.string().regex(/^[a-z0-9][a-z0-9_-]{0,99}$/);
async function readHold(key) {
  const response = await fetch("https://patella.lab3120.earth/read-ask/" + encodeURIComponent(key), {
    headers: { "Accept": "application/json", "User-Agent": "Lab3120-public-read-ask/1.0" },
    signal: AbortSignal.timeout(8000), redirect: "manual",
  });
  if (![200,404].includes(response.status)) throw new Error("Patella read-ask unavailable: HTTP " + response.status);
  const result = await response.json();
  if (response.status === 200 && (!result.found || typeof result.record?.value !== "string")) throw new Error("Invalid hold response");
  return {status:response.status, result};
}

function createServer() {
  const server = new McpServer({ name: "web-lab3120", version: "0.1.5" });
  server.registerTool("resolve", {
    description: "Find published Lab 3120 documents with this exact tag. A leading # is optional.",
    inputSchema: { tag: tagSchema },
    outputSchema: {
      matches: z.array(z.object({ title: z.string(), url: z.url(), matched_tag: z.string() })),
    },
    annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
  }, ({ tag }) => {
    const result = { matches: byTag.get(tag) ?? [] };
    return {
      structuredContent: result,
      content: [{ type: "text", text: JSON.stringify(result) }],
    };
  });
  server.registerTool("read_ask", {
    description: "Read an Operator-published public hold from Patella by exact key. LinkedIn key: operator-3120-linkedin-irl; alias: operator-3120-linkedin-url. Returns supplied data, not identity verification.",
    inputSchema: {key:holdKeySchema},
    annotations: { readOnlyHint:true, idempotentHint:true, openWorldHint:true },
  }, async ({key}) => {
    try {
      const {status,result} = await readHold(key);
      return {structuredContent:result,content:[{type:"text",text:JSON.stringify(result)}],isError:status!==200};
    } catch { return {content:[{type:"text",text:"Patella read-ask is temporarily unavailable; no hold returned."}],isError:true}; }
  });
  return server;
}

export default {
  async fetch(request, _env, ctx) {
    const path = new URL(request.url).pathname;
    if (path.startsWith("/read-ask/")) {
      if (request.method !== "GET") return new Response("Method not allowed", {status:405,headers:{Allow:"GET"}});
      const key=path.slice("/read-ask/".length);
      const headers={"Content-Type":"application/json; charset=utf-8","Cache-Control":"no-store"};
      if (!holdKeySchema.safeParse(key).success) return new Response(JSON.stringify({found:false,error:"Invalid hold key"}),{status:400,headers});
      try { const {status,result}=await readHold(key);return new Response(JSON.stringify(result),{status,headers}); }
      catch { return new Response(JSON.stringify({found:false,error:"Patella read-ask temporarily unavailable"}),{status:503,headers}); }
    }
    if (path !== "/mcp") return new Response("Not found", { status: 404 });
    const server = createServer();
    const transport = new WebStandardStreamableHTTPServerTransport({ enableJsonResponse: true });
    await server.connect(transport);
    try {
      const response = await transport.handleRequest(request);
      // The stateless service only supports finite JSON responses and notifications.
      ctx.waitUntil(server.close());
      return response;
    } catch (error) {
      await server.close();
      throw error;
    }
  },
};

