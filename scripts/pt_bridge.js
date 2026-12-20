// Packet Tracer bridge: runs job files written by scripts/pt_client.py.
// It only reads and writes inside the build folder below.
var BUILD = "D:/claude workspace/healthcare-network/build/";
var lastJob = "";
var bridgeTimer = null;
var termBuf = {};
function bridgeTick() {
    var fm = ipc.systemFileManager();
    if (!fm.fileExists(BUILD + "job.js")) return;
    var src = String(fm.getFileContents(BUILD + "job.js"));
    var m = /^\/\/JOB (\S+)[\s\S]*\/\/END\s*$/.exec(src);
    if (!m || m[1] === lastJob) return;
    lastJob = m[1];
    var out;
    try { out = { id: m[1], ok: true, value: eval(src) }; }
    catch (e) { out = { id: m[1], ok: false, error: String(e) }; }
    fm.writePlainTextToFile(BUILD + "result.json", JSON.stringify(out));
}
function main() { bridgeTimer = setInterval(bridgeTick, 400); }
function cleanUp() { if (bridgeTimer) clearInterval(bridgeTimer); }
