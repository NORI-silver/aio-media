// node で worker を読み込むための準備(Cloudflare 専用の "cloudflare:workers" を小さな代わりに置き換える)
// 使い方: node --import ./worker/test-hooks.mjs worker/test.mjs
import { register } from "node:module";
const stub = "export class DurableObject { constructor(ctx, env) { this.ctx = ctx; this.env = env; } }";
register("data:text/javascript," + encodeURIComponent(`
export async function resolve(spec, ctx, next) {
  if (spec === "cloudflare:workers") return { url: "data:text/javascript," + encodeURIComponent(${JSON.stringify(stub)}), shortCircuit: true };
  return next(spec, ctx);
}`));
