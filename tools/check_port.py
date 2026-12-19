"""Static checks for the merged source tree (not an Android build)."""
from pathlib import Path
import collections
import re
import tomllib
import xml.etree.ElementTree as ET
ROOT = Path(__file__).resolve().parents[1]
MAIN = ROOT / "android/app/src/main"
JAVA = MAIN / "java/me/kavishdevar/librepods"
X = MAIN / "resources/META-INF/xposed"

assert (X/"java_init.list").read_text().strip() == "me.kavishdevar.librepods.utils.KotlinModule"
assert (X/"native_init.list").read_text().strip() == "libl2c_fcr_hook.so"
assert set((X/"scope.list").read_text().split()) == {"com.android.bluetooth","com.google.android.bluetooth","com.xiaomi.bluetooth","com.milink.service","com.android.settings","com.google.android.settings"}
assert "minApiVersion=101" in (X/"module.prop").read_text()
models=(JAVA/"data/AirPods.kt").read_text()
for model in ["AirPods5","AirPods5WCC","AirPodsPro3"]:
    assert f"class {model}:" in models and f"{model}()" in models
assert (ROOT/"android/version.properties").read_text().startswith("major=1\nminor=0\npatch=4")
for f in ("buildSrc", "../root-module-manual"):
    assert (ROOT/"android"/f).exists()
gradle=(ROOT/"android/app/build.gradle.kts").read_text()
for needle in ["applicationId = \"me.kavishdevar.librepods\"","create(\"foss\")","create(\"play\")","zipReleaseModule","libs.dexkit","libs.miuix"]:
    assert needle in gradle, needle
lib=tomllib.loads((ROOT/"android/gradle/libs.versions.toml").read_text())
for k in ['miuix','dexkit','junit','json']:
    assert k in lib['libraries']
s=(JAVA/"services/AirPodsService.kt").read_text()
for needle in ["vendor_att_socket","smart_routing_auto_takeover","automatic_connection_ctrl_cmd", "finishAacpSession","Xiaomi", "MiLink"]:
    assert needle in s
assert 'getBoolean("vendor_att_socket", false)' in s
assert 'getBoolean("automatic_connection_ctrl_cmd", false)' in s
assert len(list((ROOT/"android/app/src/test").rglob("*Test*"))) >= 10
# Parse every XML file and confirm every app-owned Kotlin reference to a string,
# drawable, layout or XML has a corresponding default resource (or declared resource).
names=collections.defaultdict(set)
for base in [MAIN/"res", MAIN/"res-apple"]:
    for p in base.rglob("*"):
        if not p.is_file(): continue
        if p.suffix==".xml":
            root=ET.parse(p).getroot()
            if p.parent.name.startswith("values") or p.parent.name.startswith("value-"):
                items=[(e.tag,e.attrib['name']) for e in root if 'name' in e.attrib]
                assert len(set(items))==len(items),f"duplicate resource in {p}"
                if p.parent.name=="values":
                    for tag,name in items:names[tag].add(name)
                continue
        names[p.parent.name.split("-")[0]].add(p.stem)
for p in JAVA.rglob("*.kt"):
    for kind,name in re.findall(r"(?<!android\.)\bR\.(string|layout|xml|drawable|plurals)\.(\w+)",p.read_text()):
        assert name in names[kind],f"missing {kind}/{name} in {p}"
ET.parse(MAIN/"AndroidManifest.xml")
print("PASS: module Java/native entries and all six scopes")
print("PASS: upstream model catalog, FOSS/Play flavors, version, root module packaging")
print("PASS: fork stability switches and test files present")
print("PASS: XML parses, no duplicate XML entries, checked Kotlin resource references resolve")
print("NOTE: no Kotlin/NDK compilation, emulator/device test, or APK signing performed.")
