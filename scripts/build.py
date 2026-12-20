"""Build the network inside Packet Tracer through the bridge and save it as a .pkt file."""
import argparse, json, time
from design import Design, ROOT
from pt_client import run

LIB = r"""
NET = ipc.network(); TERM = {}; TERMREG = {};
LW = ipc.appWindow().getActiveWorkspace().getLogicalWorkspace();
addDev = function (t, model, name, x, y) { var n = String(LW.addDevice(t, model, x, y)); if (!n) throw "cannot add " + model; var d = NET.getDevice(n); d.setName(name); if (t < 2) d.skipBoot(); };
iosCfg = function (dev, lines) { var d = NET.getDevice(dev), bad = []; for (var i = 0; i < lines.length; i++) { var r = d.enterCommand(lines[i], i == 0 ? "global" : ""); if (r.first !== 0) bad.push(dev + ": " + lines[i] + " -> " + r.first + " " + String(r.second)); } return bad; };
"""
def page(title, body): return f"<html><head><title>{title}</title></head><body><center><h1>{title}</h1>{body}</center></body></html>"

def build(d, out, discard=False):
    J = json.dumps; run(LIB + "1")
    n = run("NET.getDeviceCount()")
    if n and not discard: raise SystemExit(f"Packet Tracer has {n} devices open. Save your work, then rerun with --discard.")
    run("ipc.appWindow().fileNew(false); 1"); time.sleep(1); run(LIB + "1")
    js = []
    for name, (model, x, y) in d.net_devices.items(): js.append(f"addDev({1 if name.startswith('SW') else 0},{J(model)},{J(name)},{x},{y});")
    for name, h in d.hosts.items(): js.append(f"addDev({9 if h['type'] == 'server' else 8},{J('Server-PT' if h['type'] == 'server' else 'PC-PT')},{J(name)},{h['x']},{h['y']});")
    js.append("addDev(9,'Server-PT','ISP-WEB',720,80);"); run("".join(js) + "1", 120)
    cables = list(d.cables) + [(n, "FastEthernet0", h["sw"], h["port"], "straight") for n, h in d.hosts.items()]
    bad = run("var bad=[];" + "".join(f"if(!LW.createLink({J(a)},{J(p)},{J(b)},{J(q)},{8101 if k == 'cross' else 8100}))bad.push({J(a + '-' + b)});" for a, p, b, q, k in cables) + "bad", 120)
    run("['R-HQ','R-CORE','R-BRANCH','R-ISP'].forEach(function(n){var c=NET.getDevice(n).getCommandLine();c.enterCommand('no');c.enterCommand('');});1")   # answer the first-boot setup question
    time.sleep(2)
    for name in d.net_devices: bad += run(f"iosCfg({J(name)},{J(d.config(name))})", 120)
    dns = d.hosts["DNS-SERVER"]["ip"]; js = []
    def static(n, a, m, gw, dn): js.append(f"var h=NET.getDevice({J(n)});h.setDhcpFlag(false);h.getPort('FastEthernet0').setIpSubnetMask({J(a)},{J(str(m))});h.setDefaultGateway({J(str(gw))});h.getProcess('DnsClient').setServerIp({J(dn)});")
    for n, h in d.hosts.items():
        l = d.lans[h["lan"]]
        if h["ip"]: static(n, h["ip"], l["net"].netmask, l["gw"], dns)
    static("ISP-WEB", "198.51.100.10", d.isp_lan.netmask, d.isp_lan[1], "0.0.0.0")
    js.append(f"var s=NET.getDevice('DNS-SERVER').getProcess('DnsServer');s.setEnable(true);s.addARecordToNameServerDb({J(d.web_name)},{J(d.hosts['WEB-SERVER']['ip'])});s.addARecordToNameServerDb({J(d.isp_name)},'198.51.100.10');s.addARecordToNameServerDb({J('files.' + d.s['domain'])},{J(d.hosts['APP-SERVER']['ip'])});")
    home = page(d.s["organisation"], "<p>Connecting the central hospital and the regional healthcare branch.</p><p>Departments: Diagnostic Laboratory, Medical Records, Hospital Administration, Pharmacy, IT Management</p>")
    for srv, html in (("WEB-SERVER", home), ("ISP-WEB", page("ISP Internet Test Site", "<p>This page is served from the ISP network, AS 100.</p>"))):
        js.append(f"var w=NET.getDevice({J(srv)}).getProcess('HttpServer');w.setEnable(true);w.setPageContents('index.html',{J(html)});")
    b = d.lans["branch"]; first = 10; users = min(b["need"], b["net"].num_addresses - 2 - first + 1)
    js.append("var p=NET.getDevice('DHCP-SERVER').getProcess('DhcpServerMain').getDhcpServerProcessByPortName('FastEthernet0');p.setEnable(true);var q=p.getPool('serverPool');"
              f"q.setNetworkMask({J(str(b['net'].network_address))},{J(str(b['net'].netmask))});q.setDefaultRouter({J(str(b['gw']))});q.setDnsServerIp({J(dns)});q.setStartIp({J(d.at('branch', first))});q.setMaxUsers({users});")
    js.append("LW.addNote(470,20,0,'Healthcare Information Exchange System');")
    js.append(f"LW.addNote(385,145,0,{J('eBGP  ' + str(d.isp_link))});LW.addNote(420,185,0,{J('OSPF Area 0  ' + str(d.links['hq_core']))});LW.addNote(1000,180,0,{J('OSPF Area 1  ' + str(d.links['core_branch']))});LW.addNote(1000,235,0,{J('Backup link  ' + str(d.links['backup']))});LW.addNote(420,45,0,{J('Internet  ' + str(d.isp_lan))});")
    js.append("LW.addNote(320,300,0,'802.1Q trunk');LW.addNote(420,372,0,'802.1Q trunk');")
    for k, x, y in (("lab", 60, 630), ("records", 330, 630), ("admin", 600, 630), ("it", 870, 630), ("pharmacy", 1140, 630), ("branch", 1410, 630), ("servers", 10, 150)):
        l = d.lans[k]; js.append(f"LW.addNote({x},{y},0,{J(l['label'] + chr(10) + 'VLAN ' + str(l['vlan']) + chr(10) + str(l['net']))});")
    for c in js: run(c + "1")
    if bad: print("Rejected:\n " + "\n ".join(bad))
    print("waiting 60 s for spanning tree, OSPF and BGP"); time.sleep(60)
    run("".join(f"NET.getDevice('{n}').setDhcpFlag(true);" for n, h in d.hosts.items() if not h["ip"]) + "1"); time.sleep(15)
    print("DHCP:", run("['BRANCH-PC1','BRANCH-PC2'].map(function(n){return n+' '+String(NET.getDevice(n).getPort('FastEthernet0').getIpAddress())})"))
    save(d, out); return bad

def save(d, out):
    for n in d.net_devices: run(f"iosCfg({json.dumps(n)},['do write memory','end'])")
    time.sleep(2); p = str(out).replace("\\", "/")
    run(f"ipc.appWindow().fileSaveAsNoPrompt({json.dumps(p)},false);1", 120); time.sleep(2); print("saved", p, out.stat().st_size, "bytes")

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--trial-x", type=int); a.add_argument("--discard", action="store_true"); a = a.parse_args()
    d = Design(a.trial_x)
    build(d, ROOT / ("build/trial.pkt" if a.trial_x else "Project_GroupNN_Healthcare.pkt"), a.discard)
