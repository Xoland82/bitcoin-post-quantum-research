"use strict";
// Replay only the two reviewed, version-bound synthetic experiments.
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
  }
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
  console.log(JSON.stringify({runtime:process.version, scope:"reviewed S1-01 and S1-02 only", records}, null, 2));
}
main();
