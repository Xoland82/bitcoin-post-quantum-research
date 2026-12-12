"use strict";
// Replay only the nine reviewed, version-bound S1/G1 synthetic experiments.
// This is a regression check, not a sandbox or independent scientific replication.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");
const { execFileSync } = require("node:child_process");
const root = fs.realpathSync(path.join(__dirname, ".."));
const rounds = [
  {
    "id": "S1-01",
    "dir": "c1-pql-s1/round-01",
    "source": "b0b5c27aeae1aff60c1bc122a55dd831679e6448",
    "result": "3d4ad0a8483637057a5425f334677d77c6cf3bc3"
  },
  {
    "id": "S1-02",
    "dir": "c1-pql-s1/round-02",
    "source": "8e17bda001618eaf5e99cf2c3df67d3d7b63f8a4",
    "result": "e327c5bd6fa46aa2d793afe8e29233c6b7a2781b"
  },
  {"id":"G1-dependence-bounds","dir":"c1-pql-g1/dependence-bounds-20261210","source":"eef91529f08765974ab0e78e4e2f3bad4cc60b8a","result":"82b86723dd69aeb53e4e98904c71c8fc89ca9125"},
  {"id":"G1-dependence-lab","dir":"c1-pql-g1/dependence-lab-20261210","source":"dda00767f94ba03f6f8569ec1a5d5b63cf2bf5ee","result":"a18df27c4b62bdcbff362d79b5320277db1faa0d"},
  {"id":"G1-higher-order-lab","dir":"c1-pql-g1/higher-order-lab-20261210","source":"8e5a25f9d9fd56dd1053f5ab8cade40011e980a4","result":"633b2ddf7385fe3a41ace7cef8b16f6b12cb8be3"},
  {"id":"G1-heterogeneous-marginal-lab","dir":"c1-pql-g1/heterogeneous-marginal-lab-20261210","source":"ea89e40cf20058fa2b563c097dcd4803725f4286","result":"2bc5577753c63c91dbfba2f08faf09dfb86471d5"},
  {"id":"S1-03","dir":"c1-pql-s1/round-03","source":"426ffc5dc70d36cdcc38856dfc7f3012c7300423","result":"7dd24a00d27d9b26fec55f531fcd53cadd999576"},
  {"id":"S1-04","dir":"c1-pql-s1/round-04","source":"d653b492098f3157ad7e3ae476fb246c0bd96513","result":"eae1372f4962f898e7f49b53623214555b25b4f8"},
  {"id":"S1-05","dir":"c1-pql-s1/round-05","source":"8573fa122240e000efa78dcaaaaba3fbce235ad8","result":"2b05fc4c7ea4c5ab69b8dd5c94f1d031e81b5251"}
];
function blob(bytes) {
  return crypto.createHash("sha1").update("blob " + bytes.length + "\0").update(bytes).digest("hex");
}
function pinned(relative, expected) {
  const full = path.join(root, relative);
  assert.equal(fs.realpathSync(full), full, "symlink or path substitution");
  assert.ok(fs.statSync(full).isFile(), "expected regular file");
  const bytes = fs.readFileSync(full);
  assert.equal(blob(bytes), expected, "pinned Git blob mismatch: " + relative);
  return {full, bytes};
}
function compare(actual, expected) {
  assert.deepStrictEqual(JSON.parse(actual), JSON.parse(expected));
}
function main() {
  const records = [];
  for (const r of rounds) {
    const source = pinned(r.dir + "/experiment.js", r.source);
    const expected = pinned(r.dir + "/result.json", r.result);
    // Negative controls use data only; no altered source is executed.
    assert.notEqual(blob(Buffer.concat([source.bytes, Buffer.from(" ")])), r.source);
    assert.throws(() => compare('{"changed":true}', expected.bytes.toString("utf8")));
    assert.throws(() => compare("not JSON", expected.bytes.toString("utf8")));
    const actual = execFileSync(process.execPath, [source.full], {
      cwd: root, env: { LANG: "C", TZ: "UTC" }, shell: false,
      timeout: 15000, killSignal: "SIGKILL", maxBuffer: 1024 * 1024,
      encoding: "utf8", stdio: ["ignore", "pipe", "pipe"]
    });
    compare(actual, expected.bytes.toString("utf8"));
    records.push({id:r.id, source_blob:r.source, result_blob:r.result,
      source_sha256:crypto.createHash("sha256").update(source.bytes).digest("hex"),
      result_sha256:crypto.createHash("sha256").update(expected.bytes).digest("hex"),
      exact_json_match:true, negative_controls:3});
  }
  console.log(JSON.stringify({runtime:process.version, scope:"reviewed S1-01 through S1-05 and four G1 checkpoints only", records}, null, 2));
}
main();
