# -*- coding: utf-8 -*-
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ZCODE_RESOURCES = r"C:\Program Files\ZCode\resources"
ORIG_ASAR = (
    os.path.join(ZCODE_RESOURCES, "app.asar.orig.v412")
    if os.path.exists(os.path.join(ZCODE_RESOURCES, "app.asar.orig.v412"))
    else os.path.join(BASE_DIR, "app.asar.orig.v412")
    if os.path.exists(os.path.join(BASE_DIR, "app.asar.orig.v412"))
    else os.path.join(ZCODE_RESOURCES, "app.asar.orig.v400")
    if os.path.exists(os.path.join(ZCODE_RESOURCES, "app.asar.orig.v400"))
    else os.path.join(BASE_DIR, "app.asar.orig.v400")
    if os.path.exists(os.path.join(BASE_DIR, "app.asar.orig.v400"))
    else os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3190")
    if os.path.exists(os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3190"))
    else os.path.join(BASE_DIR, "app.asar.orig.v3190")
    if os.path.exists(os.path.join(BASE_DIR, "app.asar.orig.v3190"))
    else os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3182")
    if os.path.exists(os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3182"))
    else os.path.join(BASE_DIR, "app.asar.orig.v3182")
    if os.path.exists(os.path.join(BASE_DIR, "app.asar.orig.v3182"))
    else os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3180")
    if os.path.exists(os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3180"))
    else os.path.join(BASE_DIR, "app.asar.orig.v3180")
    if os.path.exists(os.path.join(BASE_DIR, "app.asar.orig.v3180"))
    else os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3172")
    if os.path.exists(os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3172"))
    else os.path.join(BASE_DIR, "app.asar.orig.v3172")
    if os.path.exists(os.path.join(BASE_DIR, "app.asar.orig.v3172"))
    else os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3171")
    if os.path.exists(os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3171"))
    else os.path.join(BASE_DIR, "app.asar.orig.v3171")
    if os.path.exists(os.path.join(BASE_DIR, "app.asar.orig.v3171"))
    else os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3163")
    if os.path.exists(os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3163"))
    else os.path.join(BASE_DIR, "app.asar.orig.v3163")
    if os.path.exists(os.path.join(BASE_DIR, "app.asar.orig.v3163"))
    else os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3162")
    if os.path.exists(os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3162"))
    else os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3153")
    if os.path.exists(os.path.join(ZCODE_RESOURCES, "app.asar.orig.v3153"))
    else os.path.join(ZCODE_RESOURCES, "app.asar")
)
PATCHED_ASAR = os.path.join(BASE_DIR, "app.asar.patched")
DICT_PATH = os.path.join(BASE_DIR, "tr_dictionary_zcode.json")

MENU_TR_V2 = {
    "titleBar.menu.file": "Dosya",
    "titleBar.menu.edit": "Düzen",
    "titleBar.menu.view": "Görünüm",
    "titleBar.menu.window": "Pencere",
    "titleBar.menu.help": "Yardım",
    "titleBar.menu.file.newTask": "Yeni Görev",
    "titleBar.menu.file.openWorkspace": "Çalışma Alanı Aç...",
    "titleBar.menu.file.closeWindow": "Pencereyi Kapat",
    "titleBar.menu.edit.undo": "Geri Al",
    "titleBar.menu.edit.redo": "Yinele",
    "titleBar.menu.edit.cut": "Kes",
    "titleBar.menu.edit.copy": "Kopyala",
    "titleBar.menu.edit.paste": "Yapıştır",
    "titleBar.menu.edit.delete": "Sil",
    "titleBar.menu.edit.selectAll": "Tümünü Seç",
    "titleBar.menu.view.toggleFullScreen": "Tam Ekranı Aç/Kapat",
    "titleBar.menu.view.actualSize": "Gerçek Boyut",
    "titleBar.menu.view.zoomIn": "Yakınlaştır",
    "titleBar.menu.view.zoomOut": "Uzaklaştır",
    "titleBar.menu.window.minimize": "Küçült",
    "titleBar.menu.window.zoom": "Büyüt",
    "titleBar.menu.window.bringAllToFront": "Tümünü Öne Getir",
    "titleBar.menu.app.services": "Hizmetler",
    "titleBar.menu.app.hide": "{appName} Gizle",
    "titleBar.menu.app.hideOthers": "Diğerlerini Gizle",
    "titleBar.menu.app.showAll": "Tümünü Göster",
    "titleBar.menu.app.quit": "{appName} Uygulamasından Çık",
    "titleBar.menu.help.about": "ZCode Hakkında",
    "titleBar.menu.help.whatsNew": "Yenilikler",
    "titleBar.menu.help.checkForUpdates": "Güncellemeleri Denetle...",
    "titleBar.menu.help.toggleDevTools": "Geliştirici Araçlarını Aç/Kapat",
    "titleBar.menu.help.resourceManager": "Kaynak Yöneticisi",
    "titleBar.menu.help.toggleZCodeStdioTap": "Ajan Stdio İletişimini Yakala",
    "titleBar.menu.help.zcodeEndpoint": "ZCode Uç Noktası",
    "titleBar.menu.help.zcodeEndpoint.production": "Production (Varsayılan)",
    "titleBar.menu.help.zcodeEndpoint.test": "Test",
    "titleBar.menu.help.zcodeEndpoint.custom": "Özel...",
    "titleBar.menu.help.zcodeEndpoint.reset": "Varsayılana Sıfırla",
    "titleBar.menu.help.feedback": "Geri Bildirim Bildir...",
    "titleBar.menu.help.exportLogs": "Günlükleri Dışa Aktar",
    "titleBar.menu.help.clearAllData": "Tüm Verileri Temizle",
    "desktopMenu.help.checkingForUpdates": "Güncellemeler denetleniyor...",
    "desktopMenu.help.updateAvailableVersion": "Yeni sürüm mevcut: {version}",
    "desktopMenu.help.downloadingUpdateVersion": "Güncelleme indiriliyor: {version}...",
    "desktopMenu.help.downloadingUpdateProgress": "Güncelleme indiriliyor... {progress}",
    "desktopMenu.help.restartToUpdate": "Yeniden Başlat ve Güncelle ({version})",
    "dock.menu.showCurrentWindow": "Mevcut Pencereyi Göster",
    "tray.tooltip": "ZCode",
    "tray.menu.openZCode": "ZCode'u Aç",
    "tray.menu.quit": "Çıkış"
}

def parse_asar_header(f):
    header_raw = f.read(16)
    if len(header_raw) < 16:
        raise ValueError("Geçersiz ASAR başlığı")
    u1, str_len, u2, json_len = struct.unpack("<IIII", header_raw)
    json_bytes = f.read(json_len)
    header = json.loads(json_bytes.decode("utf-8"))
    base_offset = 8 + str_len
    return header, base_offset, str_len

def find_node(header_json, path_parts):
    node = header_json
    for part in path_parts:
        if "files" not in node or part not in node["files"]:
            return None
        node = node["files"][part]
    return node

def extract_file(f_src, node, base_offset):
    offset = int(node["offset"])
    size = int(node["size"])
    f_src.seek(base_offset + offset)
    return f_src.read(size)

def find_target_paths(header, f_src, base_offset):
    renderer_assets = header.get("files", {}).get("out", {}).get("files", {}).get("renderer", {}).get("files", {}).get("assets", {}).get("files", {})
    main_files = header.get("files", {}).get("out", {}).get("files", {}).get("main", {}).get("files", {})

    intl_file = None
    styles_file = None
    usage_parts_file = None
    validation_file = None

    for k in renderer_assets.keys():
        if k.startswith("IntlProvider-") and k.endswith(".js"):
            intl_file = k
        elif k.startswith("styles-") and k.endswith(".js"):
            styles_file = k
        elif k.startswith("usageStatsUiParts-") and k.endswith(".js"):
            usage_parts_file = k
        elif k.startswith("validation-") and k.endswith(".js"):
            validation_file = k

    menu_file = None
    for k, node in main_files.items():
        if k.startswith("chunk-") and k.endswith(".js"):
            offset = int(node["offset"])
            size = int(node["size"])
            f_src.seek(base_offset + offset)
            c = f_src.read(size).decode("utf-8", errors="ignore")
            if 'titleBar.menu.file' in c or 'Kp={"zh-CN":' in c or 'pp={' in c:
                menu_file = k
                break

    if not intl_file:
        raise FileNotFoundError("IntlProvider bundle bulunamadı!")
    if not styles_file:
        raise FileNotFoundError("Styles bundle bulunamadı!")
    if not usage_parts_file:
        raise FileNotFoundError("usageStatsUiParts bundle bulunamadı!")
    if not menu_file:
        raise FileNotFoundError("Menu chunk bundle bulunamadı!")

    res = {
        "intl": ["out", "renderer", "assets", intl_file],
        "styles": ["out", "renderer", "assets", styles_file],
        "usage_parts": ["out", "renderer", "assets", usage_parts_file],
        "menu": ["out", "main", menu_file],
        "main": ["out", "main", "index.js"],
        "html": ["out", "renderer", "index.html"],
        "resource_html": ["out", "renderer", "resource-manager.html"],
    }
    if validation_file:
        res["validation"] = ["out", "renderer", "assets", validation_file]
    return res

def patch_validation(js_content):
    # v4.0.0+ merkezi dil listesi ve etiket haritası (ml=[`zh-CN`,`en-US`,...], gl={"zh-CN":`中文简体`,...})
    if '`tr-TR`' not in js_content and '"tr-TR"' not in js_content:
        js_content = re.sub(
            r'(\[`zh-CN`,`en-US`)([^\]]*\])',
            r'\1,`tr-TR`\2',
            js_content,
            count=1
        )
        js_content = re.sub(
            r'(\{"zh-CN":`中文简体`,"en-US":`English`)',
            r'\1,"tr-TR":`Türkçe`',
            js_content,
            count=1
        )
        js_content = js_content.replace(
            'case`ko`:return`ko-KR`;',
            'case`tr`:return`tr-TR`;case`ko`:return`ko-KR`;',
            1
        )
        print("    [+] validation dil listesi (tr-TR: Türkçe) başarıyla eklendi!")
    return js_content

def patch_intl(js_content, tr_dict):
    tr_json = json.dumps(tr_dict, ensure_ascii=False)

    # Check if already patched
    if 'Object.assign({},' in js_content and 'zcode-locale-preference' in js_content:
        m_patched = re.search(r'(\w+)=\{"zh-CN":(\w+),"en-US":Object\.assign\(\{\},(\w+),\{.*?\}\}(?=,\w+=`zcode-locale-preference`)', js_content)
        if m_patched:
            var_map = m_patched.group(1)
            zh_var = m_patched.group(2)
            en_var = m_patched.group(3)
            new_val = f'{var_map}={{"zh-CN":{zh_var},"en-US":Object.assign({{}},{en_var},{tr_json})}}'
            return js_content[:m_patched.start()] + new_val + js_content[m_patched.end():]

    # v4.1.2+ native tr-TR support inside locale map
    m_native_tr = re.search(r'"tr-TR":\{\.\.\.(\w+),\.\.\.(\w+)\}', js_content)
    if m_native_tr:
        base_v = m_native_tr.group(1)
        tr_v = m_native_tr.group(2)
        js_content = js_content[:m_native_tr.start()] + f'"tr-TR":Object.assign({{}},{base_v},{tr_v},{tr_json})' + js_content[m_native_tr.end():]
        m_en = re.search(r'(\w+)=\{"zh-CN":(\w+),"en-US":(\w+),', js_content)
        if m_en:
            var_map, zh_var, en_var = m_en.group(1), m_en.group(2), m_en.group(3)
            js_content = js_content[:m_en.start()] + f'{var_map}={{"zh-CN":{zh_var},"en-US":Object.assign({{}},{en_var},{tr_json}),' + js_content[m_en.end():]
        return js_content

    # Match both multi-lang (v3.18.0+) and standard dual-lang (v3.17.2-)
    m = re.search(r'(\w+)=\{"zh-CN":(\w+),"en-US":(\w+)([,}])', js_content)
    if m:
        var_map = m.group(1)
        zh_var = m.group(2)
        en_var = m.group(3)
        delim = m.group(4)
        if delim == '}':
            replacement = f'{var_map}={{"zh-CN":{zh_var},"en-US":Object.assign({{}},{en_var},{tr_json})}}}}'
        else:
            replacement = f'{var_map}={{"zh-CN":{zh_var},"en-US":Object.assign({{}},{en_var},{tr_json}),"tr-TR":Object.assign({{}},{en_var},{tr_json}),'
        return js_content[:m.start()] + replacement + js_content[m.end():]

    target = 'g={"zh-CN":p,"en-US":m}'
    pos_g = js_content.find(target)
    if pos_g != -1:
        replacement = f'g={{"zh-CN":p,"en-US":Object.assign({{}},m,{tr_json})}}'
        return js_content[:pos_g] + replacement + js_content[pos_g + len(target):]
    return js_content

def patch_menu(js_content):
    # Main process locale listesine tr-TR ekle (var vt=["zh-CN","en-US",...])
    if '["zh-CN","en-US"' in js_content and '"tr-TR"' not in js_content:
        js_content = js_content.replace('["zh-CN","en-US"', '["zh-CN","en-US","tr-TR"', 1)
    js_content = js_content.replace('case"ko":return"ko-KR";', 'case"tr":return"tr-TR";case"ko":return"ko-KR";', 1)

    m = re.search(r'(\w+)=(\{"zh-CN":\{"titleBar\.menu\.file":.*?\}\});function\s+', js_content)
    if m:
        var_name = m.group(1)
        json_str = m.group(2)
        kp_data = json.loads(json_str)
        for k, v in MENU_TR_V2.items():
            if "en-US" in kp_data:
                kp_data["en-US"][k] = v
            if "zh-CN" in kp_data:
                kp_data["zh-CN"][k] = v
        new_kp_json = json.dumps(kp_data, ensure_ascii=False)
        return js_content[:m.start()] + f"{var_name}={new_kp_json};function " + js_content[m.end():]

    pos_kp = js_content.find('Kp={"zh-CN":')
    if pos_kp != -1:
        pos_end_kp = js_content.find('};function db(', pos_kp)
        kp_str = js_content[pos_kp + 3:pos_end_kp + 1]
        kp_data = json.loads(kp_str)
        for k, v in MENU_TR_V2.items():
            if "en-US" in kp_data:
                kp_data["en-US"][k] = v
            if "zh-CN" in kp_data:
                kp_data["zh-CN"][k] = v
        new_kp_json = json.dumps(kp_data, ensure_ascii=False)
        return js_content[:pos_kp + 3] + new_kp_json + js_content[pos_end_kp + 1:]

    # Fallback to pp menu
    pos_pp = js_content.find("pp={")
    if pos_pp != -1:
        pos_by = js_content.find("function by(", pos_pp)
        if pos_by != -1:
            pp_str = js_content[pos_pp + 3:pos_by].strip().rstrip(";")
            try:
                pp_data = json.loads(pp_str)
                if "en-US" in pp_data:
                    for k, v in MENU_TR_V2.items():
                        pp_data["en-US"][k] = v
                new_pp_json = json.dumps(pp_data, ensure_ascii=False)
                return js_content[:pos_pp] + f"pp={new_pp_json};" + js_content[pos_by:]
            except Exception:
                pass
    return js_content

def patch_styles(js_content):
    bt = "[`'\"]"

    # 1. 510 Beceri ve Resmi Eklentiler Sözlüğü
    official_p_descs = {}
    claude_tr_file = os.path.join(BASE_DIR, "claude_plugins_tr.json")
    if os.path.exists(claude_tr_file):
        with open(claude_tr_file, "r", encoding="utf-8") as _cf:
            official_p_descs.update(json.load(_cf))
    tr_p_descs_json = json.dumps(official_p_descs, ensure_ascii=False)

    official_store_names = {}
    store_tr_file = os.path.join(BASE_DIR, "store_names_tr.json")
    if os.path.exists(store_tr_file):
        with open(store_tr_file, "r", encoding="utf-8") as _sf:
            official_store_names.update(json.load(_sf))
    tr_store_names_json = json.dumps(official_store_names, ensure_ascii=False)

    # 2. Temiz Global Yardımcılar Bloğu (Top-Level Scope)
    helpers_header = f"""
/* === TURKISH LOCALIZATION HELPERS === */
const TR_ERROR_MSGS = {{
  "Model output was blocked by the provider's content safety filter.": "Model çıktısı, sağlayıcının içerik güvenliği filtresi tarafından engellendi.",
  "Prompt was blocked by the provider's content safety filter.": "İstem (prompt), sağlayıcının içerik güvenliği filtresi tarafından engellendi.",
  "Content safety filter": "İçerik güvenliği filtresi tarafından engellendi.",
  "Rate limit exceeded": "İstek sınırı (rate limit) aşıldı. Lütfen biraz bekleyin.",
  "Context length exceeded": "Modelin maksimum bağlam (token) sınırı aşıldı.",
  "maximum context length": "Modelin maksimum bağlam (token) sınırı aşıldı.",
  "token limit": "Token sınırı aşıldı.",
  "Connection timed out": "Bağlantı zaman aşımına uğradı.",
  "Request timeout": "İstek zaman aşımına uğradı.",
  "Invalid API key": "Geçersiz API anahtarı veya yetkilendirme hatası.",
  "Unauthorized": "Yetkilendirme hatası. Lütfen API anahtarını kontrol edin.",
  "Authentication failed": "Kimlik doğrulama başarısız oldu.",
  "Model is overloaded": "Model şu anda aşırı yüklü veya geçici olarak kullanılamıyor.",
  "Model unavailable": "Model şu anda kullanılamıyor.",
  "Service unavailable": "Sağlayıcı servisi şu anda kullanılamıyor.",
  "Network error": "Ağ bağlantı hatası oluştu.",
  "Internal server error": "Sağlayıcı sunucusunda dahili hata oluştu.",
  "Quota exceeded": "Kullanım kotası yetersiz.",
  "Insufficient balance": "Hesap bakiyesi yetersiz."
}};
function _trErrorMessage(msg){{
  if(!msg || typeof msg !== "string") return msg;
  let t = msg.trim();
  if(TR_ERROR_MSGS[t]) return TR_ERROR_MSGS[t];
  for(let k in TR_ERROR_MSGS){{
    if(t.toLowerCase().includes(k.toLowerCase())) return TR_ERROR_MSGS[k];
  }}
  return msg;
}}
if(typeof window!=="undefined"){{window._trErrorMessage=_trErrorMessage}};
if(typeof globalThis!=="undefined"){{globalThis._trErrorMessage=_trErrorMessage}};



const TR_AGENT_DESCS={{"general-purpose":"Karmaşık soruları araştırmak, kod aramak ve çok adımlı görevleri yürütmek için genel amaçlı ajan.","Explore":"Geniş kapsamlı aramalar için salt okunur arama ajanı.","explore":"Geniş kapsamlı aramalar için salt okunur arama ajanı.","judge":"Yalnızca görsel çıktıların kabul incelemesi için yetkili onay ajanı.","claude-security":"Özel Claude Güvenlik orkestratörü. Depoyu derinlemesine tarar, açıkları tespit eder ve çoklu ajan koordinasyonuyla yamaları otomatik olarak uygular."}};
function _trAgentDesc(e){{let n=(e&&(e.name||e.id))||"";let b=n.includes(":")?n.slice(n.indexOf(":")+1):n;let d=(e&&e.description)||"";if(b==="claude-security"||n==="claude-security"||(typeof d==="string"&&(d.startsWith("The dedicated Claude")||d.includes("orchestrator. Hand it an unattended job"))))return TR_AGENT_DESCS["claude-security"];if(TR_AGENT_DESCS[b])return TR_AGENT_DESCS[b];if(TR_AGENT_DESCS[n])return TR_AGENT_DESCS[n];return d}};

const TR_SEC_TITLES={{"Restore Legacy Sessions":"Eski Oturumları Geri Yükle","Skill Creator":"Beceri Oluşturucu","ZCode Guide":"ZCode Rehberi","Android Emulator":"Android Emülatörü","iOS Simulator":"iOS Simülatörü","Document Skills":"Belge Becerileri","Documents":"Belge Becerileri","PDF":"PDF","Presentations":"Sunum Becerileri","Spreadsheets":"Tablo Becerileri","Plugin Creator":"Eklenti Oluşturucu","Browser Use":"Browser Use","Computer Use":"Bilgisayar Kontrolü","Base44":"Base44","Cloudflare":"Cloudflare","AMD Skills":"AMD Becerileri","Amd Skills":"AMD Becerileri","Claude MD Management":"Claude MD Yönetimi","Firecrawl":"Firecrawl"}};
function _trSectionTitle(n){{if(!n)return n;let u=n.toUpperCase();if(TR_SEC_TITLES[u])return TR_SEC_TITLES[u];if(TR_SEC_TITLES[n])return TR_SEC_TITLES[n];return n}};

const TR_SKILL_DESCS={tr_p_descs_json};
if(typeof window!=="undefined"){{window.TR_SKILL_DESCS=TR_SKILL_DESCS;window.TR_P_DESCS=TR_SKILL_DESCS}};
if(typeof globalThis!=="undefined"){{globalThis.TR_SKILL_DESCS=TR_SKILL_DESCS;globalThis.TR_P_DESCS=TR_SKILL_DESCS}};

function _trSkillDesc(e){{if(!e)return"";let n=(e&&(e.name||e.id))||"";let b=n.includes(":")?n.slice(n.indexOf(":")+1):n;b=String(b).replace(/@.*$/,"").replace(/^plugin:/,"").trim();if(b.includes("/"))b=b.slice(b.lastIndexOf("/")+1);if(TR_SKILL_DESCS[b])return TR_SKILL_DESCS[b];if(TR_SKILL_DESCS[n])return TR_SKILL_DESCS[n];let d=(e&&e.description)||"";if(typeof d==="string"&&d.trim()&&TR_SKILL_DESCS[d.trim()])return TR_SKILL_DESCS[d.trim()];return d}};

const TR_CMD_DESCS={{"revise-claude-md":"Bu oturumdan öğrenilenlerle CLAUDE.md dosyasını güncelleyin.","build-agent":"Agents SDK kullanarak Cloudflare üzerinde bir yapay zeka ajanı derleyin.","build-mcp":"McpAgent kullanarak Cloudflare üzerinde uzak bir MCP sunucusu derleyin.","skill-gen":"Firecrawl kullanarak bir dokümantasyon URL'sinden eksiksiz bir Ajan Becerisi oluşturun.","android-dev":"Android emülatör geliştirme döngüsünü başlatın.","ios-dev":"iOS simülatör geliştirme döngüsünü başlatın.","restore-legacy-sessions":"Eski bir ZCode oturumunu seçin ve geri yükleyin.","workflow":"Bir görev için dinamik iş akışı tasarlayın ve başlatın.","code-review":"Bir pull request için kod incelemesi yapın.","site-badge":"Bağlı ZCode Siteleri sitesinde ZCode rozetini gizleyin veya gösterin.","site-deploy":"Bu projeyi ZCode Sitelerine dağıtın veya bağlı siteyi yeniden dağıtın.","site-logs":"Bir ZCode Siteleri dağıtımının günlüklerini gösterin ve hataları açıklayın.","site-offline":"Bağlı ZCode Siteleri sitesini çevrimdışı yapın.","site-online":"Bağlı ZCode Siteleri sitesini tekrar çevrimiçi yapın.","site-status":"Bu projeye bağlı ZCode Siteleri sitesini gösterin.","site-usage":"ZCode Siteleri kullanımını ve plan sınırlarını gösterin."}};
function _trCommandDesc(e,d){{if(!e)return d||"";if(typeof e==="string"&&!d){{let n=e.startsWith("/")?e.slice(1):e;n=n.split(" ")[0].trim();if(TR_CMD_DESCS[n])return TR_CMD_DESCS[n];if(TR_CMD_DESCS[e])return TR_CMD_DESCS[e];return e}};let n=(e&&(e.name||e.id))||(typeof e==="string"?e:"");let b=n.startsWith("/")?n.slice(1):n;b=b.split(" ")[0].trim();if(TR_CMD_DESCS[b])return TR_CMD_DESCS[b];if(TR_CMD_DESCS[n])return TR_CMD_DESCS[n];let desc=d||(e&&e.description)||"";if(typeof desc==="string"){{let s=desc.toLowerCase();if(s.includes("hide or show the zcode badge"))return TR_CMD_DESCS["site-badge"];if(s.includes("deploy this project to zcode sites"))return TR_CMD_DESCS["site-deploy"];if(s.includes("show the logs of a zcode sites"))return TR_CMD_DESCS["site-logs"];if(s.includes("take the linked zcode sites site offline"))return TR_CMD_DESCS["site-offline"];if(s.includes("bring the linked zcode sites site back online"))return TR_CMD_DESCS["site-online"];if(s.includes("show the zcode sites site linked to this project"))return TR_CMD_DESCS["site-status"];if(s.includes("show zcode sites usage and plan limits"))return TR_CMD_DESCS["site-usage"]}};return desc||""}};

const TR_CMD_HINTS={{"[goal or issue description]":"[hedef veya sorun açıklaması]","[agent-description]":"[ajan açıklaması]","[mcp-description]":"[mcp açıklaması]","<documentation-url>":"<dokümantasyon URL'si>","[what the workflow should accomplish]":"[iş akışının hedefi]","[project-name]":"[proje adı]"}};
function _trCommandHint(h){{if(!h||typeof h!=="string")return h;let t=h.trim();if(TR_CMD_HINTS[t])return TR_CMD_HINTS[t];for(let k in TR_CMD_HINTS){{if(t.includes(k))t=t.replace(k,TR_CMD_HINTS[k])}};return t}};


const TR_STORE_NAMES={tr_store_names_json};
function _trPluginName(id,raw){{let cid=(id&&String(id).replace(/@.*$/,"").replace(/^plugin:/,"").trim())||"";if(id&&TR_STORE_NAMES[id])return TR_STORE_NAMES[id];if(cid&&TR_STORE_NAMES[cid])return TR_STORE_NAMES[cid];if(raw&&TR_STORE_NAMES[raw])return TR_STORE_NAMES[raw];return raw}};
function _trPluginDesc(id,raw){{let cid=(id&&String(id).replace(/@.*$/,"").replace(/^plugin:/,"").trim())||"";if(cid==="ruic-card"||(raw&&typeof raw==="string"&&raw.toLowerCase().includes("holographic")))return "Katmanlı sanat eserleriyle holografik koleksiyon kartı üreticisi: Blender ve Three.js ile 3D paralaks kart web sitesi ve düzenlenebilir card.blend projesi üretir.";if(id&&TR_SKILL_DESCS[id])return TR_SKILL_DESCS[id];if(cid&&TR_SKILL_DESCS[cid])return TR_SKILL_DESCS[cid];if(raw&&typeof raw==="string"){{let t=raw.trim();if(TR_SKILL_DESCS[t])return TR_SKILL_DESCS[t];for(let k in TR_SKILL_DESCS){{if(t.length>15&&k.length>15&&(t.startsWith(k)||k.startsWith(t)||t.includes(k)||k.includes(t.slice(0,25))))return TR_SKILL_DESCS[k]}}}};return raw}};
const TR_AUTOMATION_TEMPLATES={{"Daily standup summary":"Sabah Geliştirici Özeti","Summarize commits, module changes, CI status, and follow-ups since the previous workday, then produce no more than five stand-up-ready highlights with blockers and next steps.":"Önceki iş gününden bu yana commit'leri, modül değişikliklerini, CI durumunu ve takip edilecekleri özetleyin; engelleri ve sonraki adımları içeren en fazla beş maddelik toplantı özeti hazırlayın.","Risk scan":"Risk Taraması","Inspect code changes from the last 24 hours for high-confidence risks involving runtime failures, data loss, authorization bypasses, resource leaks, or missing rollbacks.":"Son 24 saatteki kod değişikliklerini çalışma zamanı hataları, veri kaybı, yetkilendirme açıkları, kaynak sızıntıları veya eksik geri alma senaryoları açısından inceleyin.","Release summary":"Sürüm Özeti","Organize PRs and commits merged this week into Features, Fixes, Experience improvements, and Engineering improvements, then highlight breaking changes and remaining follow-ups.":"Bu hafta birleştirilen PR ve commit'leri Özellikler, Düzeltmeler, Deneyim ve Mühendislik iyileştirmeleri olarak düzenleyin; kritik değişiklikleri ve kalan takip maddelerini vurgulayın.","Docs sync check":"Belge Senkronizasyon Kontrolü","Compare code, configuration, API, and documentation changes from the last seven days. Identify high-confidence cases where public interfaces or behavior changed without documentation updates.":"Son yedi günün kod, yapılandırma, API ve dokümantasyon değişikliklerini karşılaştırın. Genel arayüzlerin veya sistem davranışının belgelenmeden değiştiği durumları tespit edin."}};
function _trTemplateText(txt){{if(!txt||typeof txt!=="string")return txt;let t=txt.trim();if(TR_AUTOMATION_TEMPLATES[t])return TR_AUTOMATION_TEMPLATES[t];for(let k in TR_AUTOMATION_TEMPLATES){{if(t.startsWith(k)||k.startsWith(t))return TR_AUTOMATION_TEMPLATES[k]}};return txt}};
/* === END HELPERS === */
"""

        # Son import ifadesini bulup hemen sonrasına enjekte et (ES Module sözdizimi geçerliliği için şart)
    import_matches = list(re.finditer(r'import\b[^;]+;', js_content[:150000]))
    if import_matches:
        last_import_pos = import_matches[-1].end()
        js_content = js_content[:last_import_pos] + "\n" + helpers_header + "\n" + js_content[last_import_pos:]
    else:
        js_content = helpers_header + "\n" + js_content

    # 3. Güvenli Regex Eşleştirmeleri (Sözdizimi Hatasız)
    pat_sub_sub = rf'children:(\w+)\.description\|\|(\w+)\.formatMessage\({{id:{bt}settings\.subagents\.noDescription{bt}}}\)'
    js_content = re.sub(pat_sub_sub, r'children:_trAgentDesc(\1)||\2.formatMessage({id:`settings.subagents.noDescription`})', js_content, count=0)

    pat_skill_sub = rf'children:(\w+)\.description\|\|(\w+)\.formatMessage\({{id:{bt}settings\.skills\.noDescription{bt}}}\)'
    pat_cmd_sub = rf'children:(\w+)\.description\|\|(\w+)\.formatMessage\({{id:{bt}settings\.commands\.noDescription{bt}}}\)'
    pat_hint_sub = rf'(\w+)\.argumentHint\?\(0,\$\.jsx\)\(`span`,{{className:`text-ui-base text-foreground-subtlest`,children:(\w+)\.argumentHint}}\):null'

    js_content = re.sub(pat_skill_sub, r'children:_trSkillDesc(\1)||\2.formatMessage({id:`settings.skills.noDescription`})', js_content, count=0)
    js_content = re.sub(pat_cmd_sub, r'children:_trCommandDesc(\1)||\2.formatMessage({id:`settings.commands.noDescription`})', js_content, count=0)
    js_content = re.sub(pat_hint_sub, r'\1.argumentHint?(0,$.jsx)(`span`,{className:`text-ui-base text-foreground-subtlest`,children:_trCommandHint(\2.argumentHint)}):null', js_content, count=0)

    m1 = re.search(r"function\s+(\w+)\(\{count:e,hint:t,title:n\}\)\{", js_content)
    if m1:
        js_content = re.sub(r"function\s+(\w+)\(\{count:e,hint:t,title:n\}\)\{", r"function \1({count:e,hint:t,title:n}){n=_trSectionTitle(n);", js_content, count=1)

    # 4. Tema ve Dil Menüsü Değişiklikleri
    target_theme_v3171 = '(0,$.jsx)(lb,{value:`system`,children:v.formatMessage({id:`sidebar.settings.systemDefault`})}),(0,$.jsx)(lb,{value:`zai-dark`'
    repl_theme_v3171 = '(0,$.jsx)(lb,{value:`system`,children:`Sistem Teması (Varsayılan)`}),(0,$.jsx)(lb,{value:`zai-dark`'
    js_content = js_content.replace(target_theme_v3171, repl_theme_v3171, 1)

    target_locale_v3171 = '(0,$.jsx)(lb,{value:`system`,children:v.formatMessage({id:`sidebar.settings.systemDefault`})}),(0,$.jsx)(lb,{value:`en-US`'
    repl_locale_v3171 = '(0,$.jsx)(lb,{value:`system`,children:`Sistem Dili (Varsayılan)`}),(0,$.jsx)(lb,{value:`tr-TR`,children:`Türkçe`}),(0,$.jsx)(lb,{value:`en-US`'
    js_content = js_content.replace(target_locale_v3171, repl_locale_v3171, 1)

    target_set_v3171 = ')(fh,{value:`en-US`,"data-testid":Gb(Lb,`en-US`),children:ge.formatMessage({id:`settings.locale.en-US`})})'
    repl_set_v3171 = ')(fh,{value:`en-US`,"data-testid":Gb(Lb,`en-US`),children:ge.formatMessage({id:`settings.locale.en-US`})}),(0,$.jsx)(fh,{value:`tr-TR`,"data-testid":Gb(Lb,`tr-TR`),children:`Türkçe`})'
    js_content = js_content.replace(target_set_v3171, repl_set_v3171, 1)

    
    # 5. Eklenti Mağazası Kategorileri ve Eklenti İsim/Açıklama Dinamik Yaması
    target_c9e = 'var c9e={"developer-tools":`settings.plugins.store.category.developerTools`,productivity:`settings.plugins.store.category.productivity`,utilities:`settings.plugins.store.category.utilities`,legal:`settings.plugins.store.category.legal`,template:`settings.plugins.store.category.template`,finance:`settings.plugins.store.category.finance`,other:`settings.plugins.store.category.other`};'
    repl_c9e = 'var c9e={"developer-tools":`settings.plugins.store.category.developerTools`,productivity:`settings.plugins.store.category.productivity`,utilities:`settings.plugins.store.category.utilities`,legal:`settings.plugins.store.category.legal`,template:`settings.plugins.store.category.template`,finance:`settings.plugins.store.category.finance`,"游戏/3D":`settings.plugins.store.category.game3d`,game3d:`settings.plugins.store.category.game3d`,other:`settings.plugins.store.category.other`};'
    js_content = js_content.replace(target_c9e, repl_c9e, 1)

    # v3.17.2+ p3 Otomasyon Şablonu
    target_p3 = 'function p3(e,t){let n=t?.startsWith(`zh`)??!1,r=n?e.cn:e.en,i=n?e.en:e.cn;return r?.trim()||i?.trim()||``}'
    repl_p3 = '''function p3(e,t){let n=t?.startsWith(`zh`)??!1,r=n?e.cn:e.en,i=n?e.en:e.cn;let res=r?.trim()||i?.trim()||(typeof e===`string`?e.trim():``)||``;if(typeof res===`string`&&res){let s=res.toLowerCase();if(s.includes(`summarize commits`)||s.includes(`previous workday`)||s.includes(`stand-up-ready`)||s.includes(`standup-ready`))return `Önceki iş gününden bu yana commit'leri, modül değişikliklerini, CI durumunu ve takip edilecekleri özetleyin; engelleri ve sonraki adımları içeren en fazla beş maddelik toplantı özeti hazırlayın.`;if(s.includes(`inspect code changes`)||s.includes(`last 24 hours`)||s.includes(`authorization bypasses`)||s.includes(`runtime failures`))return `Son 24 saatteki kod değişikliklerini çalışma zamanı hataları, yetkilendirme açıkları, kaynak tükenmesi ve veri kaybı riskleri açısından inceleyin.`;if(s.includes(`organize prs`)||s.includes(`merged this week`)||s.includes(`commits merged`)||s.includes(`engineering improvements`))return `Bu hafta birleştirilen PR'ları ve commit'leri Özellikler, Düzeltmeler, Deneyim geliştirmeleri ve Mühendislik iyileştirmeleri olarak düzenleyin.`;if(s.includes(`compare code`)||s.includes(`configuration, api`)||s.includes(`last seven days`)||s.includes(`public-facing api`))return `Son yedi gündeki kod, yapılandırma, API ve belge değişikliklerini karşılaştırın. Herkese açık API belgelerinin eksik kaldığı noktaları tespit edin.`;if(s===`daily standup summary`||s.includes(`standup summary`)||s.includes(`stand-up summary`))return `Sabah Geliştirici Özeti`;if(s===`risk scan`||s.includes(`risk scan`))return `Risk Taraması`;if(s===`release notes`||s.includes(`release notes`))return `Sürüm Özeti`;if(s===`doc sync check`||s.includes(`doc sync`)||s.includes(`sync check`))return `Belge Senkronizasyon Kontrolü`}if(typeof _trTemplateText===`function`)return _trTemplateText(res);return res}'''
    if target_p3 in js_content:
        js_content = js_content.replace(target_p3, repl_p3, 1)
        print("    [+] p3 (v3.17.2+) otomasyon şablonu kancası başarıyla uygulandı!")

    target_o3 = 'function o3(e,t){let n=t?.startsWith(`zh`)??!1,r=n?e.cn:e.en,i=n?e.en:e.cn;return r?.trim()||i?.trim()||``}'
    repl_o3 = '''function o3(e,t){let n=t?.startsWith(`zh`)??!1,r=n?e.cn:e.en,i=n?e.en:e.cn;let res=r?.trim()||i?.trim()||(typeof e===`string`?e.trim():``)||``;if(typeof res===`string`&&res){let s=res.toLowerCase();if(s.includes(`summarize commits`)||s.includes(`previous workday`)||s.includes(`stand-up-ready`)||s.includes(`standup-ready`))return `Önceki iş gününden bu yana commit'leri, modül değişikliklerini, CI durumunu ve takip edilecekleri özetleyin; engelleri ve sonraki adımları içeren en fazla beş maddelik toplantı özeti hazırlayın.`;if(s.includes(`inspect code changes`)||s.includes(`last 24 hours`)||s.includes(`authorization bypasses`)||s.includes(`runtime failures`))return `Son 24 saatteki kod değişikliklerini çalışma zamanı hataları, veri kaybı, yetkilendirme açıkları, kaynak sızıntıları veya eksik geri alma senaryoları açısından inceleyin.`;if(s.includes(`organize prs`)||s.includes(`merged this week`)||s.includes(`breaking changes`))return `Bu hafta birleştirilen PR ve commit'leri Özellikler, Düzeltmeler, Deneyim ve Mühendislik iyileştirmeleri olarak düzenleyin; kritik değişiklikleri ve kalan takip maddelerini vurgulayın.`;if(s.includes(`compare code`)||s.includes(`documentation changes`)||s.includes(`last seven days`)||s.includes(`public interfaces`))return `Son yedi günün kod, yapılandırma, API ve dokümantasyon değişikliklerini karşılaştırın. Genel arayüzlerin veya sistem davranışının belgelenmeden değiştiği durumları tespit edin.`;if(s.includes(`daily standup`)||s.includes(`standup summary`))return `Sabah Geliştirici Özeti`;if(s.includes(`risk scan`))return `Risk Taraması`;if(s.includes(`release summary`))return `Sürüm Özeti`;if(s.includes(`docs sync`)||s.includes(`sync check`))return `Belge Senkronizasyon Kontrolü`}if(typeof _trTemplateText===`function`)return _trTemplateText(res);return res}'''
    js_content = js_content.replace(target_o3, repl_o3, 1)

    # 4.9 Model ve Sağlayıcı Hata Mesajları Yaması
    # v4.1.2+ M0t Hata Fonksiyonu
    target_M0t_v412 = 'function M0t(e,t,n=`local`){let r=oo(e);if(r)return Yj({fallback:e.message,reasonCode:r,formatMessage:t.formatMessage});if(A0t(e))return t.formatMessage({id:n===`remote`?`chat.error.remoteNoAvailableModel`:`chat.error.noAvailableModel`});if(e.code===`CLAUDE_UNKNOWN_COMMAND`){let n=j0t(e.message);return n?n.args?t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND_WITH_ARGS`},{command:n.command,args:n.args}):t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND`},{command:n.command}):e.message}let i=xO(e);if(i)return t.formatMessage({id:i});let a=mtt(bO(e.code,e.message)??Ttt(e.code,e.message)??e.code);return a?t.formatMessage({id:a}):Ett(e.message)?t.formatMessage({id:`zcode.error.modelSuspiciousEmpty`}):k0t(e)?t.formatMessage({id:`zcode.error.ZCODE_RUNTIME_MODEL_UNAVAILABLE`}):e.code&&E0t.has(e.code)?t.formatMessage({id:`zcode.error.${e.code}`}):e.message}'
    repl_M0t_v412 = 'function M0t(e,t,n=`local`){let _inner=function(){let r=oo(e);if(r)return Yj({fallback:e.message,reasonCode:r,formatMessage:t.formatMessage});if(A0t(e))return t.formatMessage({id:n===`remote`?`chat.error.remoteNoAvailableModel`:`chat.error.noAvailableModel`});if(e.code===`CLAUDE_UNKNOWN_COMMAND`){let n=j0t(e.message);return n?n.args?t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND_WITH_ARGS`},{command:n.command,args:n.args}):t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND`},{command:n.command}):e.message}let i=xO(e);if(i)return t.formatMessage({id:i});let a=mtt(bO(e.code,e.message)??Ttt(e.code,e.message)??e.code);return a?t.formatMessage({id:a}):Ett(e.message)?t.formatMessage({id:`zcode.error.modelSuspiciousEmpty`}):k0t(e)?t.formatMessage({id:`zcode.error.ZCODE_RUNTIME_MODEL_UNAVAILABLE`}):e.code&&E0t.has(e.code)?t.formatMessage({id:`zcode.error.${e.code}`}):e.message}();return typeof _trErrorMessage===`function`?_trErrorMessage(_inner):_inner}'
    if target_M0t_v412 in js_content:
        js_content = js_content.replace(target_M0t_v412, repl_M0t_v412, 1)
        print("    [+] M0t (v4.1.2+) hata kancası başarıyla uygulandı!")

    # v4.1.2+ X6 Otomasyon Şablonu ve Ajan Tanım Fonksiyonu
    target_X6 = 'function X6(e,t){let n=t?.startsWith(`zh`)??!1,r=n?e.cn:e.en,i=n?e.en:e.cn;return r?.trim()||i?.trim()||``}'
    repl_X6 = '''function X6(e,t){let d=(typeof _trAgentDesc===`function`)?_trAgentDesc(e):` `;if(d&&d!==e.description)return d;let n=t?.startsWith(`zh`)??!1,r=n?e.cn:e.en,i=n?e.en:e.cn;let res=r?.trim()||i?.trim()||(typeof e===`string`?e.trim():``)||``;if(typeof res===`string`&&res){let s=res.toLowerCase();if(s.includes(`summarize commits`)||s.includes(`previous workday`)||s.includes(`stand-up-ready`)||s.includes(`standup-ready`))return `Önceki iş gününden bu yana commit'leri, modül değişikliklerini, CI durumunu ve takip edilecekleri özetleyin; engelleri ve sonraki adımları içeren en fazla beş maddelik toplantı özeti hazırlayın.`;if(s.includes(`inspect code changes`)||s.includes(`last 24 hours`)||s.includes(`authorization bypasses`)||s.includes(`runtime failures`))return `Son 24 saatteki kod değişikliklerini çalışma zamanı hataları, veri kaybı, yetkilendirme açıkları, kaynak sızıntıları veya eksik geri alma senaryoları açısından inceleyin.`;if(s.includes(`organize prs`)||s.includes(`merged this week`)||s.includes(`breaking changes`))return `Bu hafta birleştirilen PR ve commit'leri Özellikler, Düzeltmeler, Deneyim ve Mühendislik iyileştirmeleri olarak düzenleyin; kritik değişiklikleri ve kalan takip maddelerini vurgulayın.`;if(s.includes(`compare code`)||s.includes(`documentation changes`)||s.includes(`last seven days`)||s.includes(`public interfaces`))return `Son yedi günün kod, yapılandırma, API ve dokümantasyon değişikliklerini karşılaştırın. Genel arayüzlerin veya sistem davranışının belgelenmeden değiştiği durumları tespit edin.`;if(s.includes(`daily standup`)||s.includes(`standup summary`))return `Sabah Geliştirici Özeti`;if(s.includes(`risk scan`))return `Risk Taraması`;if(s.includes(`release summary`))return `Sürüm Özeti`;if(s.includes(`docs sync`)||s.includes(`sync check`))return `Belge Senkronizasyon Kontrolü`}if(typeof _trTemplateText===`function`)return _trTemplateText(res);return res}'''
    if target_X6 in js_content:
        js_content = js_content.replace(target_X6, repl_X6, 1)
        print("    [+] X6 (v4.1.2+) otomasyon ve ajan tanım kancası başarıyla uygulandı!")

    # v4.1.2+ Kk, qk, Jk Eklenti Başlık ve Açıklamaları
    target_Kk_v412 = 'function Kk(e,t){return ei(e,t)}'
    repl_Kk_v412 = 'function Kk(e,t){let raw=ei(e,t);let id=(e&&(e.id||e.name||e.pluginId))||"";if(typeof _trPluginName==="function")return _trPluginName(id,raw);return raw}'
    if target_Kk_v412 in js_content:
        js_content = js_content.replace(target_Kk_v412, repl_Kk_v412, 1)
        print("    [+] Kk (v4.1.2+) eklenti başlık kancası uygulandı!")

    target_qk_v412 = 'function qk(e,t){return Gr(t,e.summary?.description??e.info?.description??e.installedMeta?.description,e.listing?.descriptionI18n)}'
    repl_qk_v412 = 'function qk(e,t){let raw=Gr(t,e.summary?.description??e.info?.description??e.installedMeta?.description,e.listing?.descriptionI18n)??(e&&e.description)??"";let id=(e&&(e.id||e.name||e.pluginId))||"";if(typeof _trPluginDesc==="function")return _trPluginDesc(id,raw);return raw}'
    if target_qk_v412 in js_content:
        js_content = js_content.replace(target_qk_v412, repl_qk_v412, 1)
        print("    [+] qk (v4.1.2+) eklenti açıklama kancası uygulandı!")

    target_Jk_v412 = 'function Jk(e,t,n){let r=t?.id===e.id?t:void 0;return{name:ei(r??e,n),description:r?qk(r,n):e.description}}'
    repl_Jk_v412 = 'function Jk(e,t,n){let r=t?.id===e.id?t:void 0;let res={name:ei(r??e,n),description:r?qk(r,n):e.description};let pid=(e&&e.id)||(r&&r.id)||(e&&e.name)||"";if(typeof _trPluginName==="function")res.name=_trPluginName(pid,res.name);if(typeof _trPluginDesc==="function")res.description=_trPluginDesc(pid,res.description);return res}'
    if target_Jk_v412 in js_content:
        js_content = js_content.replace(target_Jk_v412, repl_Jk_v412, 1)
        print("    [+] Jk (v4.1.2+) eklenti birleşim kancası uygulandı!")

    # v4.0.0+ r0t Hata Fonksiyonu
    target_r0t_v400 = 'function r0t(e,t,n=`local`){let r=fo(e);if(r)return aM({fallback:e.message,reasonCode:r,formatMessage:t.formatMessage});if(t0t(e))return t.formatMessage({id:n===`remote`?`chat.error.remoteNoAvailableModel`:`chat.error.noAvailableModel`});if(e.code===`CLAUDE_UNKNOWN_COMMAND`){let n=n0t(e.message);return n?n.args?t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND_WITH_ARGS`},{command:n.command,args:n.args}):t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND`},{command:n.command}):e.message}let i=OO(e);if(i)return t.formatMessage({id:i});let a=ktt(DO(e.code,e.message)??Btt(e.code,e.message)??e.code);return a?t.formatMessage({id:a}):Vtt(e.message)?t.formatMessage({id:`zcode.error.modelSuspiciousEmpty`}):e0t(e)?t.formatMessage({id:`zcode.error.ZCODE_RUNTIME_MODEL_UNAVAILABLE`}):e.code&&Z1t.has(e.code)?t.formatMessage({id:`zcode.error.${e.code}`}):e.message}'
    repl_r0t_v400 = 'function r0t(e,t,n=`local`){let _inner=function(){let r=fo(e);if(r)return aM({fallback:e.message,reasonCode:r,formatMessage:t.formatMessage});if(t0t(e))return t.formatMessage({id:n===`remote`?`chat.error.remoteNoAvailableModel`:`chat.error.noAvailableModel`});if(e.code===`CLAUDE_UNKNOWN_COMMAND`){let n=n0t(e.message);return n?n.args?t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND_WITH_ARGS`},{command:n.command,args:n.args}):t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND`},{command:n.command}):e.message}let i=OO(e);if(i)return t.formatMessage({id:i});let a=ktt(DO(e.code,e.message)??Btt(e.code,e.message)??e.code);return a?t.formatMessage({id:a}):Vtt(e.message)?t.formatMessage({id:`zcode.error.modelSuspiciousEmpty`}):e0t(e)?t.formatMessage({id:`zcode.error.ZCODE_RUNTIME_MODEL_UNAVAILABLE`}):e.code&&Z1t.has(e.code)?t.formatMessage({id:`zcode.error.${e.code}`}):e.message}();return typeof _trErrorMessage===`function`?_trErrorMessage(_inner):_inner}'
    if target_r0t_v400 in js_content:
        js_content = js_content.replace(target_r0t_v400, repl_r0t_v400, 1)
        print("    [+] r0t (v4.0.0+) hata kancası başarıyla uygulandı!")

    # v4.0.0+ h6 Otomasyon Şablonu ve Ajan Tanım Fonksiyonu
    target_h6 = 'function h6(e,t){let n=t?.startsWith(`zh`)??!1,r=n?e.cn:e.en,i=n?e.en:e.cn;return r?.trim()||i?.trim()||``}'
    repl_h6 = '''function h6(e,t){let d=(typeof _trAgentDesc===`function`)?_trAgentDesc(e):` `;if(d&&d!==e.description)return d;let n=t?.startsWith(`zh`)??!1,r=n?e.cn:e.en,i=n?e.en:e.cn;let res=r?.trim()||i?.trim()||(typeof e===`string`?e.trim():``)||``;if(typeof res===`string`&&res){let s=res.toLowerCase();if(s.includes(`summarize commits`)||s.includes(`previous workday`)||s.includes(`stand-up-ready`)||s.includes(`standup-ready`))return `Önceki iş gününden bu yana commit'leri, modül değişikliklerini, CI durumunu ve takip edilecekleri özetleyin; engelleri ve sonraki adımları içeren en fazla beş maddelik toplantı özeti hazırlayın.`;if(s.includes(`inspect code changes`)||s.includes(`last 24 hours`)||s.includes(`authorization bypasses`)||s.includes(`runtime failures`))return `Son 24 saatteki kod değişikliklerini çalışma zamanı hataları, veri kaybı, yetkilendirme açıkları, kaynak sızıntıları veya eksik geri alma senaryoları açısından inceleyin.`;if(s.includes(`organize prs`)||s.includes(`merged this week`)||s.includes(`breaking changes`))return `Bu hafta birleştirilen PR ve commit'leri Özellikler, Düzeltmeler, Deneyim ve Mühendislik iyileştirmeleri olarak düzenleyin; kritik değişiklikleri ve kalan takip maddelerini vurgulayın.`;if(s.includes(`compare code`)||s.includes(`documentation changes`)||s.includes(`last seven days`)||s.includes(`public interfaces`))return `Son yedi günün kod, yapılandırma, API ve dokümantasyon değişikliklerini karşılaştırın. Genel arayüzlerin veya sistem davranışının belgelenmeden değiştiği durumları tespit edin.`;if(s.includes(`daily standup`)||s.includes(`standup summary`))return `Sabah Geliştirici Özeti`;if(s.includes(`risk scan`))return `Risk Taraması`;if(s.includes(`release summary`))return `Sürüm Özeti`;if(s.includes(`docs sync`)||s.includes(`sync check`))return `Belge Senkronizasyon Kontrolü`}if(typeof _trTemplateText===`function`)return _trTemplateText(res);return res}'''
    if target_h6 in js_content:
        js_content = js_content.replace(target_h6, repl_h6, 1)
        print("    [+] h6 (v4.0.0+) otomasyon ve ajan tanım kancası başarıyla uygulandı!")

    # v4.0.0+ Fot Kategori ve $k, eA, tA Eklenti Başlık ve Açıklamaları
    target_Fot_cat = 'var Fot={"developer-tools":`settings.plugins.store.category.developerTools`,productivity:`settings.plugins.store.category.productivity`,utilities:`settings.plugins.store.category.utilities`,legal:`settings.plugins.store.category.legal`,template:`settings.plugins.store.category.template`,finance:`settings.plugins.store.category.finance`,other:`settings.plugins.store.category.other`};'
    repl_Fot_cat = 'var Fot={"developer-tools":`settings.plugins.store.category.developerTools`,productivity:`settings.plugins.store.category.productivity`,utilities:`settings.plugins.store.category.utilities`,legal:`settings.plugins.store.category.legal`,template:`settings.plugins.store.category.template`,finance:`settings.plugins.store.category.finance`,"游戏/3D":`settings.plugins.store.category.game3d`,game3d:`settings.plugins.store.category.game3d`,other:`settings.plugins.store.category.other`};'
    if target_Fot_cat in js_content:
        js_content = js_content.replace(target_Fot_cat, repl_Fot_cat, 1)
        print("    [+] Fot (v4.0.0+) kategori kancası uygulandı!")

    target_dk_v400 = 'function $k(e,t){return Or(e,t)}'
    repl_dk_v400 = 'function $k(e,t){let raw=Or(e,t);let id=(e&&(e.id||e.name||e.pluginId))||"";if(typeof _trPluginName==="function")return _trPluginName(id,raw);return raw}'
    if target_dk_v400 in js_content:
        js_content = js_content.replace(target_dk_v400, repl_dk_v400, 1)
        print("    [+] $k (v4.0.0+) eklenti başlık kancası uygulandı!")

    target_eA_v400 = 'function eA(e,t){return ni(t,e.summary?.description??e.info?.description??e.installedMeta?.description,e.listing?.descriptionI18n)}'
    repl_eA_v400 = 'function eA(e,t){let raw=ni(t,e.summary?.description??e.info?.description??e.installedMeta?.description,e.listing?.descriptionI18n)??(e&&e.description)??"";let id=(e&&(e.id||e.name||e.pluginId))||"";if(typeof _trPluginDesc==="function")return _trPluginDesc(id,raw);return raw}'
    if target_eA_v400 in js_content:
        js_content = js_content.replace(target_eA_v400, repl_eA_v400, 1)
        print("    [+] eA (v4.0.0+) eklenti açıklama kancası uygulandı!")

    target_tA_v400 = 'function tA(e,t,n){let r=t?.id===e.id?t:void 0;return{name:Or(r??e,n),description:r?eA(r,n):e.description}}'
    repl_tA_v400 = 'function tA(e,t,n){let r=t?.id===e.id?t:void 0;let res={name:Or(r??e,n),description:r?eA(r,n):e.description};let pid=(e&&e.id)||(r&&r.id)||(e&&e.name)||"";if(typeof _trPluginName==="function")res.name=_trPluginName(pid,res.name);if(typeof _trPluginDesc==="function")res.description=_trPluginDesc(pid,res.description);return res}'
    if target_tA_v400 in js_content:
        js_content = js_content.replace(target_tA_v400, repl_tA_v400, 1)
        print("    [+] tA (v4.0.0+) eklenti birleşim kancası uygulandı!")

    # v3.19.0+ S$t Hata Fonksiyonu
    target_St_v3190 = 'function S$t(e,t,n=`local`){let r=Lo(e);if(r)return _M({fallback:e.message,reasonCode:r,formatMessage:t.formatMessage});if(b$t(e))return t.formatMessage({id:n===`remote`?`chat.error.remoteNoAvailableModel`:`chat.error.noAvailableModel`});if(e.code===`CLAUDE_UNKNOWN_COMMAND`){let n=x$t(e.message);return n?n.args?t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND_WITH_ARGS`},{command:n.command,args:n.args}):t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND`},{command:n.command}):e.message}let i=FO(e);if(i)return t.formatMessage({id:i});let a=mtt(PO(e.code,e.message)??Ttt(e.code,e.message)??e.code);return a?t.formatMessage({id:a}):Ett(e.message)?t.formatMessage({id:`zcode.error.modelSuspiciousEmpty`}):y$t(e)?t.formatMessage({id:`zcode.error.ZCODE_RUNTIME_MODEL_UNAVAILABLE`}):e.code&&g$t.has(e.code)?t.formatMessage({id:`zcode.error.${e.code}`}):e.message}'
    repl_St_v3190 = 'function S$t(e,t,n=`local`){let _inner=function(){let r=Lo(e);if(r)return _M({fallback:e.message,reasonCode:r,formatMessage:t.formatMessage});if(b$t(e))return t.formatMessage({id:n===`remote`?`chat.error.remoteNoAvailableModel`:`chat.error.noAvailableModel`});if(e.code===`CLAUDE_UNKNOWN_COMMAND`){let n=x$t(e.message);return n?n.args?t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND_WITH_ARGS`},{command:n.command,args:n.args}):t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND`},{command:n.command}):e.message}let i=FO(e);if(i)return t.formatMessage({id:i});let a=mtt(PO(e.code,e.message)??Ttt(e.code,e.message)??e.code);return a?t.formatMessage({id:a}):Ett(e.message)?t.formatMessage({id:`zcode.error.modelSuspiciousEmpty`}):y$t(e)?t.formatMessage({id:`zcode.error.ZCODE_RUNTIME_MODEL_UNAVAILABLE`}):e.code&&g$t.has(e.code)?t.formatMessage({id:`zcode.error.${e.code}`}):e.message}();return typeof _trErrorMessage===`function`?_trErrorMessage(_inner):_inner}'
    if target_St_v3190 in js_content:
        js_content = js_content.replace(target_St_v3190, repl_St_v3190, 1)
        print("    [+] S$t (v3.19.0+) hata kancası başarıyla uygulandı!")

    # v3.19.0+ t8 Otomasyon Şablonu ve Ajan Tanım Fonksiyonu
    target_t8 = 'function t8(e,t){let n=t?.startsWith(`zh`)??!1,r=n?e.cn:e.en,i=n?e.en:e.cn;return r?.trim()||i?.trim()||``}'
    repl_t8 = '''function t8(e,t){let d=(typeof _trAgentDesc===`function`)?_trAgentDesc(e):` `;if(d&&d!==e.description)return d;let n=t?.startsWith(`zh`)??!1,r=n?e.cn:e.en,i=n?e.en:e.cn;let res=r?.trim()||i?.trim()||(typeof e===`string`?e.trim():``)||``;if(typeof res===`string`&&res){let s=res.toLowerCase();if(s.includes(`summarize commits`)||s.includes(`previous workday`)||s.includes(`stand-up-ready`)||s.includes(`standup-ready`))return `Önceki iş gününden bu yana commit'leri, modül değişikliklerini, CI durumunu ve takip edilecekleri özetleyin; engelleri ve sonraki adımları içeren en fazla beş maddelik toplantı özeti hazırlayın.`;if(s.includes(`inspect code changes`)||s.includes(`last 24 hours`)||s.includes(`authorization bypasses`)||s.includes(`runtime failures`))return `Son 24 saatteki kod değişikliklerini çalışma zamanı hataları, veri kaybı, yetkilendirme açıkları, kaynak sızıntıları veya eksik geri alma senaryoları açısından inceleyin.`;if(s.includes(`organize prs`)||s.includes(`merged this week`)||s.includes(`breaking changes`))return `Bu hafta birleştirilen PR ve commit'leri Özellikler, Düzeltmeler, Deneyim ve Mühendislik iyileştirmeleri olarak düzenleyin; kritik değişiklikleri ve kalan takip maddelerini vurgulayın.`;if(s.includes(`compare code`)||s.includes(`documentation changes`)||s.includes(`last seven days`)||s.includes(`public interfaces`))return `Son yedi günün kod, yapılandırma, API ve dokümantasyon değişikliklerini karşılaştırın. Genel arayüzlerin veya sistem davranışının belgelenmeden değiştiği durumları tespit edin.`;if(s.includes(`daily standup`)||s.includes(`standup summary`))return `Sabah Geliştirici Özeti`;if(s.includes(`risk scan`))return `Risk Taraması`;if(s.includes(`release summary`))return `Sürüm Özeti`;if(s.includes(`docs sync`)||s.includes(`sync check`))return `Belge Senkronizasyon Kontrolü`}if(typeof _trTemplateText===`function`)return _trTemplateText(res);return res}'''
    if target_t8 in js_content:
        js_content = js_content.replace(target_t8, repl_t8, 1)
        print("    [+] t8 (v3.19.0+) otomasyon ve ajan tanım kancası başarıyla uygulandı!")

    # v3.19.0+ bot Kategori ve oA, sA, cA Eklenti Başlık ve Açıklamaları
    target_bot_cat = 'var bot={"developer-tools":`settings.plugins.store.category.developerTools`,productivity:`settings.plugins.store.category.productivity`,utilities:`settings.plugins.store.category.utilities`,legal:`settings.plugins.store.category.legal`,template:`settings.plugins.store.category.template`,finance:`settings.plugins.store.category.finance`,other:`settings.plugins.store.category.other`};'
    repl_bot_cat = 'var bot={"developer-tools":`settings.plugins.store.category.developerTools`,productivity:`settings.plugins.store.category.productivity`,utilities:`settings.plugins.store.category.utilities`,legal:`settings.plugins.store.category.legal`,template:`settings.plugins.store.category.template`,finance:`settings.plugins.store.category.finance`,"游戏/3D":`settings.plugins.store.category.game3d`,game3d:`settings.plugins.store.category.game3d`,other:`settings.plugins.store.category.other`};'
    if target_bot_cat in js_content:
        js_content = js_content.replace(target_bot_cat, repl_bot_cat, 1)
        print("    [+] bot (v3.19.0+) kategori kancası uygulandı!")

    target_oA_v3190 = 'function oA(e,t){return Or(e,t)}'
    repl_oA_v3190 = 'function oA(e,t){let raw=Or(e,t);let id=(e&&(e.id||e.name||e.pluginId))||"";if(typeof _trPluginName==="function")return _trPluginName(id,raw);return raw}'
    if target_oA_v3190 in js_content:
        js_content = js_content.replace(target_oA_v3190, repl_oA_v3190, 1)
        print("    [+] oA (v3.19.0+) eklenti başlık kancası uygulandı!")

    target_sA_v3190 = 'function sA(e,t){return ni(t,e.summary?.description??e.info?.description??e.installedMeta?.description,e.listing?.descriptionI18n)}'
    repl_sA_v3190 = 'function sA(e,t){let raw=ni(t,e.summary?.description??e.info?.description??e.installedMeta?.description,e.listing?.descriptionI18n)??(e&&e.description)??"";let id=(e&&(e.id||e.name||e.pluginId))||"";if(typeof _trPluginDesc==="function")return _trPluginDesc(id,raw);return raw}'
    if target_sA_v3190 in js_content:
        js_content = js_content.replace(target_sA_v3190, repl_sA_v3190, 1)
        print("    [+] sA (v3.19.0+) eklenti açıklama kancası uygulandı!")

    target_cA_v3190 = 'function cA(e,t,n){let r=t?.id===e.id?t:void 0;return{name:Or(r??e,n),description:r?sA(r,n):e.description}}'
    repl_cA_v3190 = 'function cA(e,t,n){let r=t?.id===e.id?t:void 0;let res={name:Or(r??e,n),description:r?sA(r,n):e.description};let pid=(e&&e.id)||(r&&r.id)||(e&&e.name)||"";if(typeof _trPluginName==="function")res.name=_trPluginName(pid,res.name);if(typeof _trPluginDesc==="function")res.description=_trPluginDesc(pid,res.description);return res}'
    if target_cA_v3190 in js_content:
        js_content = js_content.replace(target_cA_v3190, repl_cA_v3190, 1)
        print("    [+] cA (v3.19.0+) eklenti birleşim kancası uygulandı!")

    # v3.18.2+ MYt Hata Fonksiyonu
    target_MYt = 'function MYt(e,t,n=`local`){let r=Co(e);if(r)return bM({fallback:e.message,reasonCode:r,formatMessage:t.formatMessage});if(AYt(e))return t.formatMessage({id:n===`remote`?`chat.error.remoteNoAvailableModel`:`chat.error.noAvailableModel`});if(e.code===`CLAUDE_UNKNOWN_COMMAND`){let n=jYt(e.message);return n?n.args?t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND_WITH_ARGS`},{command:n.command,args:n.args}):t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND`},{command:n.command}):e.message}let i=SO(e);if(i)return t.formatMessage({id:i});let a=g9e(xO(e.code,e.message)??D9e(e.code,e.message)??e.code);return a?t.formatMessage({id:a}):O9e(e.message)?t.formatMessage({id:`zcode.error.modelSuspiciousEmpty`}):kYt(e)?t.formatMessage({id:`zcode.error.ZCODE_RUNTIME_MODEL_UNAVAILABLE`}):e.code&&EYt.has(e.code)?t.formatMessage({id:`zcode.error.${e.code}`}):e.message}'
    repl_MYt = 'function MYt(e,t,n=`local`){let _inner=function(){let r=Co(e);if(r)return bM({fallback:e.message,reasonCode:r,formatMessage:t.formatMessage});if(AYt(e))return t.formatMessage({id:n===`remote`?`chat.error.remoteNoAvailableModel`:`chat.error.noAvailableModel`});if(e.code===`CLAUDE_UNKNOWN_COMMAND`){let n=jYt(e.message);return n?n.args?t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND_WITH_ARGS`},{command:n.command,args:n.args}):t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND`},{command:n.command}):e.message}let i=SO(e);if(i)return t.formatMessage({id:i});let a=g9e(xO(e.code,e.message)??D9e(e.code,e.message)??e.code);return a?t.formatMessage({id:a}):O9e(e.message)?t.formatMessage({id:`zcode.error.modelSuspiciousEmpty`}):kYt(e)?t.formatMessage({id:`zcode.error.ZCODE_RUNTIME_MODEL_UNAVAILABLE`}):e.code&&EYt.has(e.code)?t.formatMessage({id:`zcode.error.${e.code}`}):e.message}();return typeof _trErrorMessage===`function`?_trErrorMessage(_inner):_inner}'
    if target_MYt in js_content:
        js_content = js_content.replace(target_MYt, repl_MYt, 1)
        print("    [+] MYt (v3.18.2+) hata kancası başarıyla uygulandı!")

    # v3.18.2+ r8 Ajan Tanım Fonksiyonu
    target_r8 = 'function r8(e,t){let n=t?.startsWith(`zh`)??!1,r=n?e.cn:e.en,i=n?e.en:e.cn;return r?.trim()||i?.trim()||``}'
    repl_r8 = 'function r8(e,t){let d=_trAgentDesc(e);if(d&&d!==e.description)return d;let n=t?.startsWith(`zh`)??!1,r=n?e.cn:e.en,i=n?e.en:e.cn;return r?.trim()||i?.trim()||``}'
    if target_r8 in js_content:
        js_content = js_content.replace(target_r8, repl_r8, 1)
        print("    [+] r8 (v3.18.2+) agent tanım kancası başarıyla uygulandı!")

    # v3.18.2+ wit Kategori ve qk, Jk, Yk Eklenti Başlık ve Açıklamaları
    target_wit_cat = 'var wit={"developer-tools":`settings.plugins.store.category.developerTools`,productivity:`settings.plugins.store.category.productivity`,utilities:`settings.plugins.store.category.utilities`,legal:`settings.plugins.store.category.legal`,template:`settings.plugins.store.category.template`,finance:`settings.plugins.store.category.finance`,other:`settings.plugins.store.category.other`};'
    repl_wit_cat = 'var wit={"developer-tools":`settings.plugins.store.category.developerTools`,productivity:`settings.plugins.store.category.productivity`,utilities:`settings.plugins.store.category.utilities`,legal:`settings.plugins.store.category.legal`,template:`settings.plugins.store.category.template`,finance:`settings.plugins.store.category.finance`,"游戏/3D":`settings.plugins.store.category.game3d`,game3d:`settings.plugins.store.category.game3d`,other:`settings.plugins.store.category.other`};'
    if target_wit_cat in js_content:
        js_content = js_content.replace(target_wit_cat, repl_wit_cat, 1)
        print("    [+] wit (v3.18.2+) kategori kancası uygulandı!")

    target_qk_v3182 = 'function qk(e,t){return ti(e,t)}'
    repl_qk_v3182 = 'function qk(e,t){let raw=ti(e,t);let id=(e&&(e.id||e.name||e.pluginId))||"";if(typeof _trPluginName==="function")return _trPluginName(id,raw);return raw}'
    if target_qk_v3182 in js_content:
        js_content = js_content.replace(target_qk_v3182, repl_qk_v3182, 1)
        print("    [+] qk (v3.18.2+) eklenti başlık kancası uygulandı!")

    target_Jk_v3182 = 'function Jk(e,t){return Zr(t,e.summary?.description??e.info?.description??e.installedMeta?.description,e.listing?.descriptionI18n)}'
    repl_Jk_v3182 = 'function Jk(e,t){let raw=Zr(t,e.summary?.description??e.info?.description??e.installedMeta?.description,e.listing?.descriptionI18n)??(e&&e.description)??"";let id=(e&&(e.id||e.name||e.pluginId))||"";if(typeof _trPluginDesc==="function")return _trPluginDesc(id,raw);return raw}'
    if target_Jk_v3182 in js_content:
        js_content = js_content.replace(target_Jk_v3182, repl_Jk_v3182, 1)
        print("    [+] Jk (v3.18.2+) eklenti açıklama kancası uygulandı!")

    target_Yk_v3182 = 'function Yk(e,t,n){let r=t?.id===e.id?t:void 0;return{name:ti(r??e,n),description:r?Jk(r,n):e.description}}'
    repl_Yk_v3182 = 'function Yk(e,t,n){let r=t?.id===e.id?t:void 0;let res={name:ti(r??e,n),description:r?Jk(r,n):e.description};let pid=(e&&e.id)||(r&&r.id)||(e&&e.name)||"";if(typeof _trPluginName==="function")res.name=_trPluginName(pid,res.name);if(typeof _trPluginDesc==="function")res.description=_trPluginDesc(pid,res.description);return res}'
    if target_Yk_v3182 in js_content:
        js_content = js_content.replace(target_Yk_v3182, repl_Yk_v3182, 1)
        print("    [+] Yk (v3.18.2+) eklenti birleşim kancası uygulandı!")

    # v3.18.0+ DYt Hata Fonksiyonu
    target_DYt = 'function DYt(e,t,n=`local`){let r=bo(e);if(r)return SM({fallback:e.message,reasonCode:r,formatMessage:t.formatMessage});if(TYt(e))return t.formatMessage({id:n===`remote`?`chat.error.remoteNoAvailableModel`:`chat.error.noAvailableModel`});if(e.code===`CLAUDE_UNKNOWN_COMMAND`){let n=EYt(e.message);return n?n.args?t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND_WITH_ARGS`},{command:n.command,args:n.args}):t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND`},{command:n.command}):e.message}let i=xO(e);if(i)return t.formatMessage({id:i});let a=c9e(bO(e.code,e.message)??y9e(e.code,e.message)??e.code);return a?t.formatMessage({id:a}):b9e(e.message)?t.formatMessage({id:`zcode.error.modelSuspiciousEmpty`}):wYt(e)?t.formatMessage({id:`zcode.error.ZCODE_RUNTIME_MODEL_UNAVAILABLE`}):e.code&&xYt.has(e.code)?t.formatMessage({id:`zcode.error.${e.code}`}):e.message}'
    repl_DYt = 'function DYt(e,t,n=`local`){let _inner=function(){let r=bo(e);if(r)return SM({fallback:e.message,reasonCode:r,formatMessage:t.formatMessage});if(TYt(e))return t.formatMessage({id:n===`remote`?`chat.error.remoteNoAvailableModel`:`chat.error.noAvailableModel`});if(e.code===`CLAUDE_UNKNOWN_COMMAND`){let n=EYt(e.message);return n?n.args?t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND_WITH_ARGS`},{command:n.command,args:n.args}):t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND`},{command:n.command}):e.message}let i=xO(e);if(i)return t.formatMessage({id:i});let a=c9e(bO(e.code,e.message)??y9e(e.code,e.message)??e.code);return a?t.formatMessage({id:a}):b9e(e.message)?t.formatMessage({id:`zcode.error.modelSuspiciousEmpty`}):wYt(e)?t.formatMessage({id:`zcode.error.ZCODE_RUNTIME_MODEL_UNAVAILABLE`}):e.code&&xYt.has(e.code)?t.formatMessage({id:`zcode.error.${e.code}`}):e.message}();return typeof _trErrorMessage===`function`?_trErrorMessage(_inner):_inner}'
    if target_DYt in js_content:
        js_content = js_content.replace(target_DYt, repl_DYt, 1)
        print("    [+] DYt (v3.18.0+) hata kancası başarıyla uygulandı!")

    # v3.18.0+ n8 Ajan Tanım Fonksiyonu
    target_n8 = 'function n8(e,t){let n=t?.startsWith(`zh`)??!1,r=n?e.cn:e.en,i=n?e.en:e.cn;return r?.trim()||i?.trim()||``}'
    repl_n8 = 'function n8(e,t){let d=_trAgentDesc(e);if(d&&d!==e.description)return d;let n=t?.startsWith(`zh`)??!1,r=n?e.cn:e.en,i=n?e.en:e.cn;return r?.trim()||i?.trim()||``}'
    if target_n8 in js_content:
        js_content = js_content.replace(target_n8, repl_n8, 1)
        print("    [+] n8 (v3.18.0+) agent tanım kancası başarıyla uygulandı!")

    # v3.18.0+ Kk, qk, Jk Eklenti Başlık ve Açıklamaları
    target_git_cat = 'var git={"developer-tools":`settings.plugins.store.category.developerTools`,productivity:`settings.plugins.store.category.productivity`,utilities:`settings.plugins.store.category.utilities`,legal:`settings.plugins.store.category.legal`,template:`settings.plugins.store.category.template`,finance:`settings.plugins.store.category.finance`,other:`settings.plugins.store.category.other`};'
    repl_git_cat = 'var git={"developer-tools":`settings.plugins.store.category.developerTools`,productivity:`settings.plugins.store.category.productivity`,utilities:`settings.plugins.store.category.utilities`,legal:`settings.plugins.store.category.legal`,template:`settings.plugins.store.category.template`,finance:`settings.plugins.store.category.finance`,"游戏/3D":`settings.plugins.store.category.game3d`,game3d:`settings.plugins.store.category.game3d`,other:`settings.plugins.store.category.other`};'
    if target_git_cat in js_content:
        js_content = js_content.replace(target_git_cat, repl_git_cat, 1)
        print("    [+] git (v3.18.0+) kategori kancası uygulandı!")

    target_Kk = 'function Kk(e,t){return Xr(e,t)}'
    repl_Kk = 'function Kk(e,t){let raw=Xr(e,t);let id=(e&&(e.id||e.name||e.pluginId))||"";if(typeof _trPluginName==="function")return _trPluginName(id,raw);return raw}'
    if target_Kk in js_content:
        js_content = js_content.replace(target_Kk, repl_Kk, 1)
        print("    [+] Kk (v3.18.0+) eklenti başlık kancası uygulandı!")

    target_qk = 'function qk(e,t){return Jr(t,e.summary?.description??e.info?.description??e.installedMeta?.description,e.listing?.descriptionI18n)}'
    repl_qk = 'function qk(e,t){let raw=Jr(t,e.summary?.description??e.info?.description??e.installedMeta?.description,e.listing?.descriptionI18n)??(e&&e.description)??"";let id=(e&&(e.id||e.name||e.pluginId))||"";if(typeof _trPluginDesc==="function")return _trPluginDesc(id,raw);return raw}'
    if target_qk in js_content:
        js_content = js_content.replace(target_qk, repl_qk, 1)
        print("    [+] qk (v3.18.0+) eklenti açıklama kancası uygulandı!")

    target_Jk = 'function Jk(e,t,n){let r=t?.id===e.id?t:void 0;return{name:Xr(r??e,n),description:r?qk(r,n):e.description}}'
    repl_Jk = 'function Jk(e,t,n){let r=t?.id===e.id?t:void 0;let res={name:Xr(r??e,n),description:r?qk(r,n):e.description};let pid=(e&&e.id)||(r&&r.id)||(e&&e.name)||"";if(typeof _trPluginName==="function")res.name=_trPluginName(pid,res.name);if(typeof _trPluginDesc==="function")res.description=_trPluginDesc(pid,res.description);return res}'
    if target_Jk in js_content:
        js_content = js_content.replace(target_Jk, repl_Jk, 1)
        print("    [+] Jk (v3.18.0+) eklenti birleşim kancası uygulandı!")

    # v3.17.2+ bVt Hata Fonksiyonu
    target_bVt = 'function bVt(e,t,n=`local`){let r=za(e);if(r)return DA({fallback:e.message,reasonCode:r,formatMessage:t.formatMessage});if(vVt(e))return t.formatMessage({id:n===`remote`?`chat.error.remoteNoAvailableModel`:`chat.error.noAvailableModel`});if(e.code===`CLAUDE_UNKNOWN_COMMAND`){let n=yVt(e.message);return n?n.args?t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND_WITH_ARGS`},{command:n.command,args:n.args}):t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND`},{command:n.command}):e.message}let i=HD(e);if(i)return t.formatMessage({id:i});let a=h8e(VD(e.code,e.message)??E8e(e.code,e.message)??e.code);return a?t.formatMessage({id:a}):D8e(e.message)?t.formatMessage({id:`zcode.error.modelSuspiciousEmpty`}):e.code&&gVt.has(e.code)?t.formatMessage({id:`zcode.error.${e.code}`}):e.message}'
    repl_bVt = 'function bVt(e,t,n=`local`){let r=za(e);if(r){let _res=DA({fallback:e.message,reasonCode:r,formatMessage:t.formatMessage});return typeof _trErrorMessage===`function`?_trErrorMessage(_res):_res}if(vVt(e))return t.formatMessage({id:n===`remote`?`chat.error.remoteNoAvailableModel`:`chat.error.noAvailableModel`});if(e.code===`CLAUDE_UNKNOWN_COMMAND`){let n=yVt(e.message);let _res=n?(n.args?t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND_WITH_ARGS`},{command:n.command,args:n.args}):t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND`},{command:n.command})):e.message;return typeof _trErrorMessage===`function`?_trErrorMessage(_res):_res}let i=HD(e);if(i)return t.formatMessage({id:i});let a=h8e(VD(e.code,e.message)??E8e(e.code,e.message)??e.code);let _res=a?t.formatMessage({id:a}):D8e(e.message)?t.formatMessage({id:`zcode.error.modelSuspiciousEmpty`}):e.code&&gVt.has(e.code)?t.formatMessage({id:`zcode.error.${e.code}`}):e.message;return typeof _trErrorMessage===`function`?_trErrorMessage(_res):_res}'
    if target_bVt in js_content:
        js_content = js_content.replace(target_bVt, repl_bVt, 1)
        print("    [+] bVt (v3.17.2+) hata kancası başarıyla uygulandı!")

    target_ZBt = 'function ZBt(e,t,n=`local`){let r=jo(e);if(r)return Ik({fallback:e.message,reasonCode:r,formatMessage:t.formatMessage});if(YBt(e))return t.formatMessage({id:n===`remote`?`chat.error.remoteNoAvailableModel`:`chat.error.noAvailableModel`});if(e.code===`CLAUDE_UNKNOWN_COMMAND`){let n=XBt(e.message);return n?n.args?t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND_WITH_ARGS`},{command:n.command,args:n.args}):t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND`},{command:n.command}):e.message}let i=ZE(e);if(i)return t.formatMessage({id:i});let a=u6e(XE(e.code,e.message)??x6e(e.code,e.message)??e.code);return a?t.formatMessage({id:a}):S6e(e.message)?t.formatMessage({id:`zcode.error.modelSuspiciousEmpty`}):e.code&&qBt.has(e.code)?t.formatMessage({id:`zcode.error.${e.code}`}):e.message}'
    repl_ZBt = 'function ZBt(e,t,n=`local`){let r=jo(e);if(r){let _res=Ik({fallback:e.message,reasonCode:r,formatMessage:t.formatMessage});return typeof _trErrorMessage===`function`?_trErrorMessage(_res):_res}if(YBt(e))return t.formatMessage({id:n===`remote`?`chat.error.remoteNoAvailableModel`:`chat.error.noAvailableModel`});if(e.code===`CLAUDE_UNKNOWN_COMMAND`){let n=XBt(e.message);let _res=n?(n.args?t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND_WITH_ARGS`},{command:n.command,args:n.args}):t.formatMessage({id:`zcode.error.CLAUDE_UNKNOWN_COMMAND`},{command:n.command})):e.message;return typeof _trErrorMessage===`function`?_trErrorMessage(_res):_res}let i=ZE(e);if(i)return t.formatMessage({id:i});let a=u6e(XE(e.code,e.message)??x6e(e.code,e.message)??e.code);let _res=a?t.formatMessage({id:a}):S6e(e.message)?t.formatMessage({id:`zcode.error.modelSuspiciousEmpty`}):e.code&&qBt.has(e.code)?t.formatMessage({id:`zcode.error.${e.code}`}):e.message;return typeof _trErrorMessage===`function`?_trErrorMessage(_res):_res}'
    if target_ZBt in js_content:
        js_content = js_content.replace(target_ZBt, repl_ZBt, 1)
        print("    [+] ZBt hata mesajı kancası başarıyla uygulandı!")

    # 4.10 Kupon / Bilet Geçerlilik Tarihi ve Animasyon Yaması
    target_endsAt = 'endsAtPrefix:t===`zh-CN`?`有效期至`:`Valid until`,replayLabel:t===`zh-CN`?`重播`:`Replay`'
    repl_endsAt = 'endsAtPrefix:t===`zh-CN`?`有效期至`:`Geçerlilik tarihi:`,replayLabel:t===`zh-CN`?`重播`:`Animasyonu Tekrar Oynat`'
    if target_endsAt in js_content:
        js_content = js_content.replace(target_endsAt, repl_endsAt, 1)
        print("    [+] endsAtPrefix ve replayLabel kupon yaması başarıyla uygulandı!")



    # v3.17.2+ KO, qO, JO Eklenti Başlık ve Açıklamaları
    target_met = 'var met={"developer-tools":`settings.plugins.store.category.developerTools`,productivity:`settings.plugins.store.category.productivity`,utilities:`settings.plugins.store.category.utilities`,legal:`settings.plugins.store.category.legal`,template:`settings.plugins.store.category.template`,finance:`settings.plugins.store.category.finance`,other:`settings.plugins.store.category.other`};'
    repl_met = 'var met={"developer-tools":`settings.plugins.store.category.developerTools`,productivity:`settings.plugins.store.category.productivity`,utilities:`settings.plugins.store.category.utilities`,legal:`settings.plugins.store.category.legal`,template:`settings.plugins.store.category.template`,finance:`settings.plugins.store.category.finance`,other:`settings.plugins.store.category.other`,games:`settings.plugins.store.category.games`,security:`settings.plugins.store.category.security`};'
    if target_met in js_content:
        js_content = js_content.replace(target_met, repl_met, 1)
        print("    [+] met (v3.17.2+) kategori kancası uygulandı!")

    target_KO = 'function KO(e,t){return ji(e,t)}'
    repl_KO = 'function KO(e,t){let raw=ji(e,t);let id=(e&&(e.id||e.name||e.pluginId))||"";if(typeof _trPluginName==="function")return _trPluginName(id,raw);return raw}'
    if target_KO in js_content:
        js_content = js_content.replace(target_KO, repl_KO, 1)
        print("    [+] KO (v3.17.2+) eklenti başlık kancası uygulandı!")

    target_qO = 'function qO(e,t){return zn(t,e.summary?.description??e.info?.description??e.installedMeta?.description,e.listing?.descriptionI18n)}'
    repl_qO = 'function qO(e,t){let raw=zn(t,e.summary?.description??e.info?.description??e.installedMeta?.description,e.listing?.descriptionI18n)??(e&&e.description)??"";let id=(e&&(e.id||e.name||e.pluginId))||"";if(typeof _trPluginDesc==="function")return _trPluginDesc(id,raw);return raw}'
    if target_qO in js_content:
        js_content = js_content.replace(target_qO, repl_qO, 1)
        print("    [+] qO (v3.17.2+) eklenti açıklama kancası uygulandı!")

    target_JO = 'function JO(e,t,n){let r=t?.id===e.id?t:void 0;return{name:ji(r??e,n),description:r?qO(r,n):e.description}}'
    repl_JO = 'function JO(e,t,n){let r=t?.id===e.id?t:void 0;let res={name:ji(r??e,n),description:r?qO(r,n):e.description};let pid=(e&&e.id)||(r&&r.id)||(e&&e.name)||"";if(typeof _trPluginName==="function")res.name=_trPluginName(pid,res.name);if(typeof _trPluginDesc==="function")res.description=_trPluginDesc(pid,res.description);return res}'
    if target_JO in js_content:
        js_content = js_content.replace(target_JO, repl_JO, 1)
        print("    [+] JO (v3.17.2+) eklenti birleşim kancası uygulandı!")

    target_tO = 'function tO(e,t){return ki(e,t)}'
    repl_tO = 'function tO(e,t){let raw=ki(e,t);let id=(e&&(e.id||e.name||e.pluginId))||"";if(typeof _trPluginName==="function")return _trPluginName(id,raw);return raw}'
    js_content = js_content.replace(target_tO, repl_tO, 1)

    target_nO = 'function nO(e,t){return xr(t,e.summary?.description??e.info?.description??e.installedMeta?.description,e.listing?.descriptionI18n)}'
    repl_nO = 'function nO(e,t){let raw=xr(t,e.summary?.description??e.info?.description??e.installedMeta?.description,e.listing?.descriptionI18n)??(e&&e.description)??"";let id=(e&&(e.id||e.name||e.pluginId))||"";if(typeof _trPluginDesc==="function")return _trPluginDesc(id,raw);return raw}'
    js_content = js_content.replace(target_nO, repl_nO, 1)

    target_rO = 'function rO(e,t,n){let r=t?.id===e.id?t:void 0;return{name:ki(r??e,n),description:r?nO(r,n):e.description}}'
    repl_rO = 'function rO(e,t,n){let r=t?.id===e.id?t:void 0;let res={name:ki(r??e,n),description:r?nO(r,n):e.description};let pid=(e&&e.id)||(r&&r.id)||(e&&e.name)||"";if(typeof _trPluginName==="function")res.name=_trPluginName(pid,res.name);if(typeof _trPluginDesc==="function")res.description=_trPluginDesc(pid,res.description);return res}'
    js_content = js_content.replace(target_rO, repl_rO, 1)

    # 5.1 Beceriler ve Komutlar Listesi ve Detayı Kancaları
    target_skill_list = '(0,$.jsx)(`div`,{className:`mt-0.5 truncate text-ui-sm text-foreground-subtle`,children:e.description||g.formatMessage({id:`settings.skills.noDescription`})})'
    repl_skill_list = '(0,$.jsx)(`div`,{className:`mt-0.5 truncate text-ui-sm text-foreground-subtle`,children:(_trSkillDesc(e)||e.description)||g.formatMessage({id:`settings.skills.noDescription`})})'
    js_content = js_content.replace(target_skill_list, repl_skill_list, 1)

    target_skill_detail = '(0,$.jsx)(`div`,{className:`max-h-40 overflow-auto whitespace-pre-wrap text-ui-base/relaxed text-foreground-subtle`,children:ke.description||g.formatMessage({id:`settings.skills.noDescription`})})'
    repl_skill_detail = '(0,$.jsx)(`div`,{className:`max-h-40 overflow-auto whitespace-pre-wrap text-ui-base/relaxed text-foreground-subtle`,children:(_trSkillDesc(ke)||ke.description)||g.formatMessage({id:`settings.skills.noDescription`})})'
    js_content = js_content.replace(target_skill_detail, repl_skill_detail, 1)

    target_command_list = '(0,$.jsx)(`p`,{className:`mt-0.5 line-clamp-2 text-ui-sm text-foreground-subtle`,children:e.description||a.formatMessage({id:`settings.commands.noDescription`})})'
    repl_command_list = '(0,$.jsx)(`p`,{className:`mt-0.5 line-clamp-2 text-ui-sm text-foreground-subtle`,children:(_trCommandDesc(e)||e.description)||a.formatMessage({id:`settings.commands.noDescription`})})'
    js_content = js_content.replace(target_command_list, repl_command_list, 1)

    # 6. Göreceli Zaman Formatlayıcı (3 days ago -> 3 gün önce)
    # 6. Göreceli Zaman ve Tarih Formatlayıcıları (Tümü Türkçe tr-TR'ye kancalandı)
    js_content = js_content.replace('new Intl.RelativeTimeFormat(e,', 'new Intl.RelativeTimeFormat("tr-TR",')
    js_content = js_content.replace('new Intl.RelativeTimeFormat(t,', 'new Intl.RelativeTimeFormat("tr-TR",')
    js_content = js_content.replace('new Intl.DateTimeFormat(e,', 'new Intl.DateTimeFormat("tr-TR",')
    js_content = js_content.replace('new Intl.DateTimeFormat(t,', 'new Intl.DateTimeFormat("tr-TR",')
    js_content = js_content.replace('new Intl.DateTimeFormat(o,', 'new Intl.DateTimeFormat("tr-TR",')
    js_content = js_content.replace('new Intl.DateTimeFormat(n,', 'new Intl.DateTimeFormat("tr-TR",')
    js_content = js_content.replace('new Intl.DateTimeFormat(i,', 'new Intl.DateTimeFormat("tr-TR",')
    js_content = js_content.replace('new Intl.DateTimeFormat(c,', 'new Intl.DateTimeFormat("tr-TR",')
    js_content = js_content.replace('new Intl.DateTimeFormat(`en-US`,', 'new Intl.DateTimeFormat("tr-TR",')
    js_content = js_content.replace('.toLocaleString(t)', '.toLocaleString("tr-TR")')
    js_content = js_content.replace('.toLocaleDateString(t)', '.toLocaleDateString("tr-TR")')

    # Hardcoded Computer Use label
    js_content = js_content.replace('label:{cn:`电脑控制`,en:`Computer Use`}', 'label:{cn:`电脑控制`,en:`Bilgisayar Kontrolü`}')
    return js_content

def patch_usage_parts(js_content):
    js_content = js_content.replace('DateTimeFormat(e,', 'DateTimeFormat("tr-TR",')
    js_content = js_content.replace('NumberFormat(e,', 'NumberFormat("tr-TR",')
    js_content = js_content.replace('NumberFormat(e||void 0,', 'NumberFormat("tr-TR",')
    return js_content

def patch_main(js_content):
    js_content = js_content.replace("\\u8D44\\u6E90\\u7BA1\\u7406\\u5668", "Kaynak Yöneticisi")
    js_content = js_content.replace("资源管理器", "Kaynak Yöneticisi")
    js_content = js_content.replace('MU="Resource Manager"', 'MU="Kaynak Yöneticisi"')
    js_content = js_content.replace('"Resource Manager"', '"Kaynak Yöneticisi"')
    
    # Dialogs & OS Messages
    dialog_replacements = {
        'Open external ZCode link?': 'Harici ZCode bağlantısı açılsın mı?',
        'Open this folder in ZCode?': 'Bu klasör ZCode\'da açılsın mı?',
        'Pull Mobile Logs': 'Mobil Günlükleri Çek',
        'App permission request': 'Uygulama İzin İsteği',
        'Clear All Data': 'Tüm Verileri Temizle',
        'Architecture Mismatch': 'Mimari Uyuşmazlığı',
        'The installed build does not match your machine': 'Yüklü sürüm bu makineyle eşleşmiyor',
        'Update ZCode': 'ZCode\'u Güncelle',
        'The current version can no longer be used': 'Mevcut sürüm artık kullanılamaz'
    }
    for k, v in dialog_replacements.items():
        js_content = js_content.replace(k, v)
        
    return js_content

def patch_resource_html(html_content):
    html_content = html_content.replace("<title>Resource Manager</title>", "<title>Kaynak Yöneticisi</title>")
    return patch_html(html_content)

def patch_html(html_content):
    if "zcode-tr-dom-patch" in html_content:
        return html_content

    dom_script = r"""<script id="zcode-tr-dom-patch">
(function() {
  const DOM_MAP = {
    "Design": "Tasarım",
    "Design workflow for UI, web, app prototypes and HTML decks, delivered as workspace files.": "Çalışma alanı dosyaları olarak teslim edilen kullanıcı arayüzü, web, uygulama prototipleri ve HTML sunumları için tasarım iş akışı.",
    "Design workflow skill for HTML design drafts, prototypes and HTML decks, published as a built-in official ZCode plugin.": "Resmi yerleşik ZCode eklentisi olarak yayınlanan HTML tasarım taslakları, prototipler ve sunumlar için tasarım iş akışı becerisi.",
    "根据文字或参考图片生成视频，适合制作广告、社媒短片和创意视频。": "Metin veya referans görsellerden video oluşturun; reklamlar, sosyal medya kısa videoları ve yaratıcı videolar üretmek için idealdir.",
    "Generate videos from text or reference images. Create ads, social clips, and creative videos.": "Metin veya referans görsellerden video oluşturun; reklamlar, sosyal medya kısa videoları ve yaratıcı videolar üretmek için idealdir.",
    "ZCode 官方视频生成：用文字生成短视频，或按参考素材、首尾帧生成，结果保存到工作区。": "Resmi ZCode video üretimi: metinden, referans medyadan veya ilk/son karelerden kısa videolar oluşturup çalışma alanına kaydedin.",
    "Official ZCode video generation: create a short video from text, reference media, or first/last frames, and save it to the workspace.": "Resmi ZCode video üretimi: metinden, referans medyadan veya ilk/son karelerden kısa videolar oluşturup çalışma alanına kaydedin.",
    "ZCode 官方生图：用文字生成图片，或按一张参考图改图，结果保存到工作区。": "Resmi ZCode görsel üretimi: metinden yeni görsel oluşturun veya bir referans görseli düzenleyip çalışma alanına kaydedin.",
    "Official ZCode image generation: create an image from text, or edit one reference image, and save it to the workspace.": "Resmi ZCode görsel üretimi: metinden yeni görsel oluşturun veya bir referans görseli düzenleyip çalışma alanına kaydedin.",
    "将单张或多视角图片转换为 3D 模型，支持贴图和模型拆件，便于继续编辑或制作 3D 资产。": "Tekli veya çok açılı görselleri 3B modellere dönüştürün; kolay düzenleme ve 3B varlık üretimi için doku kaplama ve parçalara ayırma desteği sunar.",
    "Turn single or multi-view images into 3D models, add textures, and split models into parts for further editing and asset creation.": "Tekli veya çok açılı görselleri 3B modellere dönüştürün; kolay düzenleme ve 3B varlık üretimi için doku kaplama ve parçalara ayırma desteği sunar.",
    "根据文字或参考图片生成 3D 模型，支持低模（Smart Low Poly）、重新贴图、骨骼绑定和预设动画，适合制作角色、道具和 3D 展示素材。": "Metin veya referans görsellerden 3B modeller oluşturun; Smart Low Poly, yeniden doku kaplama, iskelet bağlama ve hazır animasyonlar sunar.",
    "Generate 3D models from text or reference images, create Smart Low Poly models, retexture existing models, and add rigs and preset animations for characters, props, and 3D presentations.": "Metin veya referans görsellerden 3B modeller oluşturun; Smart Low Poly, yeniden doku kaplama, iskelet bağlama ve hazır animasyonlar sunar.",
    "根据文字或图片生成 3D 模型，支持贴图、减面、格式转换、人形角色绑骨与预设动画，适合制作游戏资产和 3D 展示素材。": "Metin veya görsellerden 3B modeller oluşturun; doku kaplama, poligon azaltma, format dönüştürme, insansı iskelet bağlama ve hazır animasyonlar içerir.",
    "Generate 3D models from text or images, with texturing, mesh simplification, format conversion, humanoid rigging, and preset animations.": "Metin veya görsellerden 3B modeller oluşturun; doku kaplama, poligon azaltma, format dönüştürme, insansı iskelet bağlama ve hazır animasyonlar içerir.",
    "把 RFAuto 射频/微波 EDA 框架接入 ZCode 会话：提供 208 个 MCP 工具（器件综合、仿真作业、质量门、结果判读），另附一个判读裁判 agent 和 7 张器件技能卡。所有物理数字都出自 RFAuto 确定性内核与求解器，不由模型生成。": "RFAuto RF/mikrodalga EDA çerçevesini ZCode oturumuna bağlayın: cihaz sentezi, simülasyon işleri, kalite kapıları ve sonuç değerlendirmesi için 208 deterministik MCP aracı ile uzman ajan.",
    "Drive the RFAuto RF/microwave EDA framework from any ZCode session: 208 deterministic MCP tools covering device synthesis, simulation jobs, quality gates, and result verdicts, plus a judge agent and device skill cards. Every physical number comes from the RFAuto deterministic kernel and solvers, never from the model.": "RFAuto RF/mikrodalga EDA çerçevesini ZCode oturumuna bağlayın: cihaz sentezi, simülasyon işleri, kalite kapıları ve sonuç değerlendirmesi için 208 deterministik MCP aracı ile uzman ajan.",
    "Daily standup summary": "Sabah Geliştirici Özeti",
    "Model output was blocked by the provider's content safety filter.": "Model çıktısı, sağlayıcının içerik güvenliği filtresi tarafından engellendi.",
    "Prompt was blocked by the provider's content safety filter.": "İstem (prompt), sağlayıcının içerik güvenliği filtresi tarafından engellendi.",
    "Summarize commits, module changes, CI status, and follow-ups since the previous workday, then produce no more than five stand-up-ready highlights with blockers and next steps.": "Önceki iş gününden bu yana commit'leri, modül değişikliklerini, CI durumunu ve takip edilecekleri özetleyin; engelleri ve sonraki adımları içeren en fazla beş maddelik toplantı özeti hazırlayın.",
    "Risk scan": "Risk Taraması",
    "Inspect code changes from the last 24 hours for high-confidence risks involving runtime failures, data loss, authorization bypasses, resource leaks, or missing rollbacks.": "Son 24 saatteki kod değişikliklerini çalışma zamanı hataları, veri kaybı, yetkilendirme açıkları, kaynak sızıntıları veya eksik geri alma senaryoları açısından inceleyin.",
    "Release summary": "Sürüm Özeti",
    "Organize PRs and commits merged this week into Features, Fixes, Experience improvements, and Engineering improvements, then highlight breaking changes and remaining follow-ups.": "Bu hafta birleştirilen PR ve commit'leri Özellikler, Düzeltmeler, Deneyim ve Mühendislik iyileştirmeleri olarak düzenleyin; kritik değişiklikleri ve kalan takip maddelerini vurgulayın.",
    "Docs sync check": "Belge Senkronizasyon Kontrolü",
    "Compare code, configuration, API, and documentation changes from the last seven days. Identify high-confidence cases where public interfaces or behavior changed without documentation updates.": "Son yedi günün kod, yapılandırma, API ve dokümantasyon değişikliklerini karşılaştırın. Genel arayüzlerin veya sistem davranışının belgelenmeden değiştiği durumları tespit edin.",
    // 1024 Programmer's Day Surprise Modal
    "YOUR PROGRAMMER'S DAY SURPRISE": "PROGRAMCILAR GÜNÜ SÜRPRİZİNİZ",
    // ZCode Weekend Build Modal
    "ZCODE WEEKEND BUILD": "ZCODE HAFTA SONU DERLEMESİ",
    "ZCode Weekend Build": "ZCode Hafta Sonu Derlemesi",
    "Weekend Build": "Hafta Sonu Derlemesi",
    "500,000,000 Tokens": "500.000.000 Token",
    "500M Tokens": "500M Token",
    "GLM-5.3-Flash · 500M Tokens": "GLM-5.3-Flash · 500M Token",
    "GLM-5.3-Flash . 500M Tokens": "GLM-5.3-Flash · 500M Token",
    "500,000,000": "500.000.000",
    "500M": "500M",
    "Tokens": "Token",
    "tokens": "token",
    "Valid until": "Son Geçerlilik:",
    "You now have access to ZCODE WEEKEND BUILD": "Artık ZCODE HAFTA SONU DERLEMESİ'ne erişiminiz var",
    "You now have access to": "Artık erişiminiz var:",
    "GLM-5.3-Flash will be available on Oct 30, 2026 18:00.": "GLM-5.3-Flash 30 Ekim 2026 18:00'de kullanıma açılacaktır.",
    "GLM-5.3-Flash will be available on": "GLM-5.3-Flash tarihinde kullanıma açılacaktır:",
    "Oct 30, 2026 18:00.": "30 Ekim 2026 18:00.",
    "Oct 30, 2026 18:00": "30 Ekim 2026 18:00",
    "Oct 30, 2026": "30 Ekim 2026",
    "Nov 2, 2026": "2 Kasım 2026",
    "11/2/2026, 4:00:00 AM": "2 Kasım 2026 04:00",
    "11/2/2026": "02.11.2026",
    "Your programmer's day surprise": "Programcılar Günü Sürpriziniz",
    "Your gift pack is open": "Hediye Paketiniz Açıldı",
    "Your gift pack is open.": "Hediye Paketiniz Açıldı.",
    "1024 · INVITATION": "1024 · DAVETİYE",
    "INVITATION": "DAVETİYE",
    "Invitation": "Davetiye",
    "TOKENS": "TOKEN",
    "Tokens": "Token",
    "tokens": "token",
    "500,000,000 TOKENS": "500.000.000 TOKEN",
    "500,000,000": "500.000.000",
    "1024 · PROGRAMMER'S DAY": "1024 · PROGRAMCILAR GÜNÜ",
    "PROGRAMMER'S DAY": "PROGRAMCILAR GÜNÜ",
    "Programmer's Day": "Programcılar Günü",
    "You now have access to ZCode 1024 Dev Day": "Artık ZCode 1024 Geliştirici Günü'ne erişiminiz var",
    "You now have access to ZCode 1024 Dev Day.": "Artık ZCode 1024 Geliştirici Günü'ne erişiminiz var.",
    "GLM-5.3-Flash will be available on Oct 23, 2026 18:00.": "GLM-5.3-Flash 23 Ekim 2026 18:00'de kullanıma açılacaktır.",
    "GLM-5.3 will be available on Oct 23, 2026 18:00.": "GLM-5.3 23 Ekim 2026 18:00'de kullanıma açılacaktır.",
    "GLM-5.3-Flash will be available on Oct 23, 2026 18:00": "GLM-5.3-Flash 23 Ekim 2026 18:00'de kullanıma açılacaktır",
    "GLM-5.3 will be available on Oct 23, 2026 18:00": "GLM-5.3 23 Ekim 2026 18:00'de kullanıma açılacaktır",
    "Valid until Oct 26, 2026 04:00": "Son Geçerlilik: 26 Ekim 2026 04:00",
    "Valid until": "Son Geçerlilik:",
    "Got it": "Anladım",
    "Share": "Paylaş",

    "Select a running container": "Çalışan Bir Konteyner Seçin",
    "Çalışan bir konteyner seçin": "Çalışan Bir Konteyner Seçin",
    "Kopyala Markdown": "Markdown'ı Kopyala",
    "Copy Markdown": "Markdown'ı Kopyala",
    "Önizle table": "Tabloyu Önizle",
    "Preview table": "Tabloyu Önizle",
    "Özel key": "Özel Anahtar",
    "Resource İndir method": "Kaynak İndirme Yöntemi",
    "Resource download method": "Kaynak İndirme Yöntemi",
    "Visualize 1": "Görselleştirme 1",
    "Visualize": "Görselleştirme",
    "Community": "Topluluk",
    "App plugins": "Uygulama eklentileri",
    "Delegate tasks to other AI agents over A2A through a local AgentNetwork gateway.": "Yerel bir AgentNetwork ağ geçidi üzerinden A2A ile diğer yapay zeka ajanlarına görevler atayın.",
    "Delegate tasks to other AI agents": "Diğer yapay zeka ajanlarına görevler atayın",
    "This computer": "Bu bilgisayar",
    "Kullanıcı - This computer": "Kullanıcı - Bu bilgisayar",
    "User - This computer": "Kullanıcı - Bu bilgisayar",
    "Connection preferences": "Bağlantı tercihleri",
    "Connection Preferences": "Bağlantı Tercihleri",
    "Reconnect automatically at startup": "Başlangıçta otomatik olarak yeniden bağlan",
    "Reconnects devices seen online in the last 7 days at startup. Changes take effect on the next startup.": "Son 7 gün içinde çevrimiçi görülen cihazlara başlangıçta otomatik olarak yeniden bağlanır. Değişiklikler bir sonraki başlangıçta geçerli olur.",
    "No remote device connections yet.": "Henüz uzak cihaz bağlantısı yok.",
    "New connection": "Yeni bağlantı",
    "+ New connection": "+ Yeni bağlantı",
    "Select a running container": "Çalışan Bir Konteyner Seçin",
    "Running containers": "Çalışan konteynerler",
    "Enter Docker manually": "Docker'ı manuel girin",
    "formu": "Form",
    "(recommended)": "(Önerilen)",
    "Otomatik (recommended)": "Otomatik (Önerilen)",
    "Manage Modeller": "Modelleri Yönet",
    "Manage Models": "Modelleri Yönet",
    "Manage models": "Modelleri Yönet",
    "Selected Çalışma Alanları": "Seçili Çalışma Alanları",
    "Selected İşle": "Seçili Commit",
    "Connection Ayarlar": "Bağlantı Ayarları",
    "Görev title": "Görev Başlığı",
    "Görev name": "Görev Adı",
    "İstek description": "İstek Açıklaması",
    "This model does not accept image inputs. Send this request without images, or use a model that supports image input.": "Bu model görsel girişlerini desteklemiyor. Bu isteği görsel olmadan gönderin veya görsel desteği olan bir model kullanın.",
    "This model does not accept image inputs.": "Bu model görsel girişlerini desteklemiyor.",
    "Send this request without images, or use a model that supports image input.": "Bu isteği görsel olmadan gönderin veya görsel desteği olan bir model kullanın.",
    "Turn execution failed": "Tur yürütme başarısız oldu",
    "Computer Use": "Bilgisayar Kontrolü",
    "Parameters": "Parametreler",
    "Tool Call": "Araç Çağrısı",
    "Execution Details": "Yürütme Ayrıntıları",
    "Weekly Summary": "Haftalık Özet",
    "Error Fix": "Hata Düzeltme",
    "PPT Creation": "Sunum (PPT) Hazırlama",
    "Idle-time task": "Boş Zaman Görevi",
    "Idle-time Task": "Boş Zaman Görevi",
    "idle-time task": "Boş Zaman Görevi",
    "Idle-time tasks": "Boş Zaman Görevleri",
    "Idle-time Tasks": "Boş Zaman Görevleri",
    "Idle-time Görev": "Boş Zaman Görevi",
    "idle-time Görev": "Boş Zaman Görevi",
    "Morning dev brief": "Sabah Geliştirici Özeti",
    "Risk scan": "Risk Taraması",
    "Release brief": "Sürüm Özeti",
    "Documentation sync check": "Belge Senkronizasyon Kontrolü",
    "Oluştur Zamanlandı Görev": "Zamanlanmış Görev Oluştur",
    "Zamanlandı Görev template": "Zamanlanmış Görev Şablonları",
    "Zamanlandı Görev": "Zamanlanmış Görev",
    "Eklenti Marketplace": "Eklenti Mağazası",
    "Günlük At 10:00": "Her gün 10:00'da",
    "Haftalık olarak Fri'da, 16:00'de": "Haftalık olarak Cuma günü, 16:00'da",
    "Haftalık olarak Çar'da, 15:00'de": "Haftalık olarak Çarşamba günü, 15:00'te",
    "Model output was blocked by the provider\'s content safety filter.": "Model çıktısı, sağlayıcının içerik güvenliği filtresi tarafından engellendi.",
    "Prompt was blocked by the provider\'s content safety filter.": "İstem (prompt), sağlayıcının içerik güvenliği filtresi tarafından engellendi.",
    "Valid until": "Geçerlilik tarihi:",
    "Replay": "Animasyonu Tekrar Oynat",
    "Hide or show the ZCode badge on the linked ZCode Sites site.": "Bağlı ZCode Sites sitesinde ZCode rozetini gizleyin veya gösterin.",
    "Deploy this project to ZCode Sites, or redeploy the linked site.": "Bu projeyi ZCode Sites\'a dağıtın veya bağlı siteyi yeniden dağıtın.",
    "Show the logs of a ZCode Sites deployment and explain any failure.": "Bir ZCode Sites dağıtımının günlüklerini gösterin ve olası hataları açıklayın.",
    "Take the linked ZCode Sites site offline.": "Bağlı ZCode Sites sitesini çevrimdışı duruma getirin.",
    "Bring the linked ZCode Sites site back online.": "Bağlı ZCode Sites sitesini tekrar çevrimiçi duruma getirin.",
    "Show the ZCode Sites site linked to this project.": "Bu projeye bağlı ZCode Sites sitesini gösterin.",
    "Show ZCode Sites usage and plan limits.": "ZCode Sites kullanımını ve plan sınırlarını gösterin.",
    "Personal plans": "Bireysel Planlar",
    "Team plans": "Ekip Planları",
    "Personal Plans": "Bireysel Planlar",
    "Team Plans": "Ekip Planları",
    "Monthly": "Aylık",
    "Quarterly -20%": "3 Aylık -%20",
    "Yearly -30%": "Yıllık -%30",
    "Quarterly": "3 Aylık",
    "Yearly": "Yıllık",
    "Subscribe": "Abone Ol",
    "Ended": "Sona Erdi",
    "Expired": "Süresi Doldu",
    "Ideal for getting started": "Başlangıç için ideal",
    "5-day free trial, including:": "5 günlük ücretsiz deneme, şunları içerir:",
    "5-day free trial": "5 günlük ücretsiz deneme",
    "Configure custom models with BYOK": "BYOK ile özel modelleri yapılandırın",
    "Occasional free token offers": "Dönemsel ücretsiz token teklifleri",
    "Weekend Build": "Hafta Sonu Derlemesi",
    "Global Build": "Küresel Derleme",
    "Lightweight repo iteration": "Hafif repo geliştirmesi",
    "Rolling access to the latest flagship models and features": "En yeni amiral gemisi modellere ve özelliklere kesintisiz erişim",
    "Supports 20+ coding tools, including ZCode": "ZCode dahil 20+ kodlama aracını destekler",
    "ZCode-exclusive benefits:": "ZCode'a özel avantajlar:",
    "Idle-time tasks: 1/day Free token": "Boş zaman görevleri: Günde 1 Ücretsiz token",
    "Idle-time tasks: 3/day Free token": "Boş zaman görevleri: Günde 3 Ücretsiz token",
    "Idle-time tasks: 5/day Free token": "Boş zaman görevleri: Günde 5 Ücretsiz token",
    "Idle-time tasks: 1/day": "Boş zaman görevleri: Günde 1",
    "Idle-time tasks: 3/day": "Boş zaman görevleri: Günde 3",
    "Idle-time tasks: 5/day": "Boş zaman görevleri: Günde 5",
    "Idle-time tasks": "Boş zaman görevleri",
    "Free token": "Ücretsiz token",
    "free token": "ücretsiz token",
    "Reset the 5-hour quota during idle hours": "Boş zaman saatlerinde 5 saatlik kotayı sıfırlama",
    "ZCode MCP benefits": "ZCode MCP avantajları",
    "150% quota with a limited-time usage multiplier discount": "Sınırlı süreli kullanım çarpanı indirimiyle %150 kota",
    "Everything in Lite": "Lite'taki her şey dahil",
    "Everything in Pro": "Pro'daki her şey dahil",
    "Priority access to the latest flagship models and features": "En yeni amiral gemisi modellere ve özelliklere öncelikli erişim",
    "Includes a curated selection of MCP tools": "Seçkin MCP araçları koleksiyonu içerir",
    "Faster generation speeds": "Daha yüksek üretim hızları",
    "Built for advanced users working on mid-to-large repos": "Orta ve büyük repolarda çalışan ileri düzey kullanıcılar için üretildi",
    "First access to the latest flagship models and features": "En yeni amiral gemisi modellere ve özelliklere ilk erişim",
    "Dedicated resources during peak times": "Yoğun saatlerde ayrılmış kaynaklar",
    "Code Review": "Kod İncelemesi",
    "Refactor": "Yeniden Düzenleme",
    "Explain Code": "Kodu Açıkla",
    "Generate Tests": "Test Üret",
    "Optimize": "Optimize Et",
    "General-purpose agent for researching complex questions, searching for code, and executing multi-step tasks.": "Karmaşık soruları araştırmak, kod aramak ve çok adımlı görevleri yürütmek için genel amaçlı ajan.",
    "Read-only search agent for broad fan-out searches.": "Geniş kapsamlı aramalar için salt okunur arama ajanı.",
    "THE single visual acceptance pass for a rendered deliverable of these types only — pptx, docx, xlsx, pdf, poster, chart; for anything else, do not use it...": "Yalnızca pptx, docx, xlsx, pdf, poster ve grafik türündeki görsel çıktıların kabul incelemesi için tek yetkili görsel onay ajanı.",
    "Restore Legacy Sessions": "Eski Oturumları Geri Yükle",
    "Skill Creator": "Beceri Oluşturucu",
    "ZCode Guide": "ZCode Rehberi",
    "Android Emulator": "Android Emülatörü",
    "Document Skills": "Belge Becerileri",
    "Documents": "Belge Becerileri",
    "DOCUMENTS": "Belge Becerileri",
        "Presentations": "Sunum Becerileri",
    "PRESENTATIONS": "Sunum Becerileri",
    "Spreadsheets": "Tablo Becerileri",
    "SPREADSHEETS": "Tablo Becerileri",
    "Plugin Creator": "Eklenti Oluşturucu",
    "PLUGIN CREATOR": "Eklenti Oluşturucu",
    "Microsoft Foundry": "Microsoft Foundry",
    "MICROSOFT FOUNDRY": "Microsoft Foundry",
    "Unified kullanıcı & permission management": "Birleşik kullanıcı ve yetki yönetimi",
    "Unified user & permission management": "Birleşik kullanıcı ve yetki yönetimi",
    "Unified seat & permission management": "Birleşik kullanıcı ve yetki yönetimi",
    "Team analytics & dashboard": "Ekip analizleri ve gösterge paneli",
    "Flexible usage billing": "Esnek kullanım faturalandırması",
    "Centralized billing & invoicing": "Merkezi faturalandırma ve fatura yönetimi",
    "Default data privacy": "Varsayılan veri gizliliği",
    "All Standard benefits": "Tüm Standart avantajları dahil",
    "Early access to new models & features": "Yeni modellere ve özelliklere erken erişim",
    "Priority resource allocation during peak hours": "Yoğun saatlerde öncelikli kaynak tahsisi",
    "per kullanıcı/ay": "/ kullanıcı / ay",
    "per user/month": "/ kullanıcı / ay",
    "per user / month": "/ kullanıcı / ay",
    "per seat/month": "/ kullanıcı / ay",
    "per seat / month": "/ kullanıcı / ay",
    "66,000 Credits / week": "Haftalık 66.000 Kredi",
    "155,000 Credits / week": "Haftalık 155.000 Kredi",
    "Credits / week": "Kredi / hafta",
    "Credits/week": "Kredi / hafta",
    "Start the Android emulator development loop.": "Android emülatör geliştirme döngüsünü başlatın.",
    "Start the iOS simulator development loop.": "iOS simülatör geliştirme döngüsünü başlatın.",
    "Select and restore a legacy ZCode session.": "Eski bir ZCode oturumunu seçin ve geri yükleyin.",
    "[goal or issue description]": "[hedef veya sorun açıklaması]",
    "[agent/workspace/session filters]": "[ajan/çalışma alanı/oturum filtreleri]",
    "Absolute Yolunu Kopyala": "Mutlak Yolu Kopyala",
    "Copy absolute path": "Mutlak Yolu Kopyala",
    "Copy Absolute Path": "Mutlak Yolu Kopyala",
    "Claude Security": "Claude Güvenlik",
    "Amd Skills": "AMD Becerileri",
    "AMD Skills": "AMD Becerileri",
    "Claude Code Setup": "Claude Code Kurulumu",
    "Claude Md Management": "Claude MD Yönetimi",
    "Chrome Devtools MCP": "Chrome DevTools MCP",
    "Chrome DevTools MCP": "Chrome DevTools MCP",
    "Request verification configuration read failed": "İstek doğrulama yapılandırması okunamadı",
    "Request verification configuration is unavailable": "İstek doğrulama yapılandırması kullanılamıyor",
    "Provider request auth is unavailable": "Sağlayıcı istek kimlik doğrulaması kullanılamıyor",
    "Account request auth resolver returned no material": "Hesap yetkilendirme çözümleyicisi geçerli veri döndürmedi",
    "The dedicated Claude Security orchestrator. Hand it an unattended job — \"fully scan this repository and patch what you find; I understand it will use a lot of token\" — and it runs the whole thing itself: capturing the revision, driving the multi-agent scan through..": "Özel Claude Güvenlik yöneticisi. Gözetimsiz bir tarama görevi verin; revizyonu yakalar, çoklu ajan güvenlik taramasını baştan sona yönetir ve bulunan açıkları yamalar.",
    "Implements the fix for one finding inside a scratch workspace clone, staged for review and delivery as a patch file; dispatched by the fix job, not for direct invocation.": "Tespit edilen bir güvenlik açığı için geçici çalışma alanında düzeltmeyi uygular ve inceleme için bir yama dosyası hazırlar; düzeltme işi tarafından otomatik çalıştırılır.",
    "The single verifier per fix round — reviews the workspace's staged diff against the finding, runs the tests, and states the three confidence claims a patch file must earn; dispatched by the fix job, not for direct invocation.": "Düzeltme turundaki tek yetkili doğrulayıcı: çalışma alanındaki farkı (diff) bulguya göre inceler, testleri çalıştırır ve yama güvenilirlik kriterlerini onaylar; düzeltme işi tarafından otomatik çalıştırılır.",
    "Restricted read-only repository cartographer dispatched by the Claude Security scan workflow to partition the tree into components and account for every top-level directory; not for direct invocation or vulnerability research.": "Claude Güvenlik taraması tarafından dizin ağacını bileşenlere bölmek ve tüm üst düzey dizinleri haritalamak için görevlendirilen salt okunur repo haritalayıcı.",
    "Restricted read-only loader dispatched by the Claude Security scan workflow to return one candidates file from the run directory; not for direct invocation.": "Claude Güvenlik taraması tarafından çalışma dizininden aday bir dosyayı yüklemek için görevlendirilen salt okunur dosya yükleyici.",
    "Restricted read-only vulnerability researcher dispatched by the Claude Security scan workflow; not for direct invocation or general exploration.": "Claude Güvenlik iş akışı tarafından derinlemesine güvenlik açıklarını araştırmak üzere görevlendirilen salt okunur güvenlik araştırmacısı.",
    "Restricted read-only verifier dispatched by the Claude Security scan workflow to vote on one candidate finding; not for direct invocation.": "Claude Güvenlik iş akışı tarafından tespit edilen aday bulguları doğrulamak ve oylamak için görevlendirilen salt okunur doğrulayıcı.",
  };

  const SORTED_DOM_KEYS = Object.keys(DOM_MAP).sort((a, b) => b.length - a.length);

  let isTranslating = false;

  function translateNode(n) {
    if (!n) return;
    if (n.nodeType === 3) {
      let raw = n.nodeValue;
      if (!raw) return;
      let rawNorm = raw.replace(/\u00a0/g, " ");
      let clean = rawNorm.trim().replace(/\s+/g, " ");
      if (!clean) return;
      if (DOM_MAP[clean]) {
        let mLead = rawNorm.match(/^\s+/);
        let mTrail = rawNorm.match(/\s+$/);
        let lead = mLead ? mLead[0] : "";
        let trail = mTrail ? mTrail[0] : "";
        let targetVal = lead + DOM_MAP[clean] + trail;
        if (n.nodeValue !== targetVal) n.nodeValue = targetVal;
        return;
      }
      let modified = rawNorm;
      for (const k of SORTED_DOM_KEYS) {
        if (modified.includes(k)) {
          modified = modified.replaceAll(k, DOM_MAP[k]);
        }
      }
            if (clean.includes("will be available on")) {
        if (clean.startsWith("Request verification configuration read failed") || clean.includes("verification configuration read failed")) {
        modified = "İstek doğrulama yapılandırması okunamadı";
      } else if (clean.startsWith("Request verification configuration is unavailable")) {
        modified = "İstek doğrulama yapılandırması kullanılamıyor";
      } else if (clean.startsWith("Provider request auth is unavailable")) {
        modified = "Sağlayıcı istek kimlik doğrulaması kullanılamıyor";
      } else if (clean.startsWith("Account request auth resolver returned no material")) {
        modified = "Hesap yetkilendirme çözümleyicisi geçerli veri döndürmedi";
      }
      modified = modified.replace("will be available on", "tarihinde kullanıma açılacaktır:").replace("Oct", "Ekim");
      }
      if (clean.startsWith("Valid until")) {
        modified = modified.replace("Valid until", "Son Geçerlilik:").replace("Oct", "Ekim");
      }
      if (clean.startsWith("6x Lite usage") || clean.startsWith("6× Lite usage")) {
        modified = "6 kat Lite kullanımı + Tüm Lite avantajları";
      } else if (clean.startsWith("14x Lite usage") || clean.startsWith("14× Lite usage")) {
        modified = "14 kat Lite kullanımı + Tüm Lite avantajları";
      } else if (clean.startsWith("20x Lite usage") || clean.startsWith("20× Lite usage")) {
        modified = "20 kat Lite kullanımı + Tüm Pro avantajları";
      } else if (clean.startsWith("THE single visual acceptance pass") || clean.startsWith("THE single visual acceptance")) {
        modified = "Yalnızca pptx, docx, xlsx, pdf, poster ve grafik türündeki görsel çıktıların kabul incelemesi için tek yetkili görsel onay ajanı.";
      } else if (clean.startsWith("General-purpose agent")) {
        modified = "Karmaşık soruları araştırmak, kod aramak ve çok adımlı görevleri yürütmek için genel amaçlı ajan.";
      } else if (clean.startsWith("Read-only search agent")) {
        modified = "Geniş kapsamlı aramalar için salt okunur arama ajanı.";
      } else if (clean.startsWith("Use when ZCode needs to inspect")) {
        modified = "ZCode'un ~/.zcode/v2/sessions altındaki eski ACP dönemi ZCode oturumlarını yeni ZCode görev/oturum depolarına aktarması, incelemesi veya planlaması gerektiğinde kullanın. Eski sohbet geçmişini taşıma veya önceki oturumları geri yükleme sorularında tetiklenir.";
      } else if (clean.startsWith("Create new skills")) {
        modified = "Yeni beceriler oluşturun, mevcut becerileri düzenleyin ve ifadeleri iyileştirin. Sıfırdan SKILL.md yazarken, mevcut becerileri geliştirirken, tekrarlanan iş akışlarını yeniden kullanılabilir becerilere dönüştürürken veya beceri tetikleyicilerini giderirken kullanın.";
      } else if (clean.startsWith("Use to diagnose and fix ZCode custom slash-command")) {
        modified = "ZCode istemcisindeki özel eğik çizgi komutu (/komut) yapılandırma sorunlarını teşhis etmek ve düzeltmek için kullanın. Bir komut eksik olduğunda, bir beceri/ajan tarafından geçersiz kılındığında, ayrıştırılamadığında, kapsamlarda yinelenen adlara sahip olduğunda veya çalıştırılamadığında geçerlidir.";
      } else if (clean.startsWith("Use to diagnose and fix ZCode hook configuration")) {
        modified = "ZCode istemcisindeki kanca (hook) yapılandırma sorunlarını teşhis etmek ve düzeltmek için kullanın. Bir kanca tetiklenmediğinde, bir olay adı yanlış olduğunda, bir eşleştirici eşleşmediğinde, bir komut dosyası başarısız olduğunda veya kanca sıralaması/izinleri beklenmeyen davranışlara yol açtığında geçerlidir.";
      } else if (clean.startsWith("Use to diagnose and fix ZCode MCP")) {
        modified = "ZCode istemcisindeki MCP (Model Bağlam Protokolü) sunucu yapılandırma sorunlarını teşhis etmek ve düzeltmek için kullanın. Bir MCP sunucusu bağlanmadığında, araçları eksik olduğunda, işlemi hata ile sonlandığında, aktarım protokolü (stdio veya SSE) yanlış yapılandırıldığında veya ortam değişkenleri hatalı olduğunda geçerlidir.";
      } else if (clean.startsWith("Use to diagnose and fix ZCode plugin")) {
        modified = "ZCode istemcisindeki eklenti ve mağaza sorunlarını teşhis etmek ve düzeltmek için kullanın. Bir eklenti listelenmediğinde, mağaza ekleme veya eklenti yükleme başarısız olduğunda, bir eklenti komutu/becerisi/ajanı eksik olduğunda veya bir eklenti yapılandırması bozulduğunda geçerlidir.";
      } else if (clean.startsWith("Use to diagnose and fix ZCode skill configuration")) {
        modified = "ZCode istemcisindeki beceri yapılandırma sorunlarını teşhis etmek ve düzeltmek için kullanın. Bir beceri keşfedilmediğinde, yüklü olduğu halde otomatik tetiklenmediğinde, dosyaları eksik olduğunda, frontmatter ayrıştırma hataları verdiğinde veya kapsamlarda yinelenen adlara sahip olduğunda geçerlidir.";
      } else if (clean.startsWith("Use when configuring ZCode") && clean.includes("extension resources")) {
        modified = "ZCode istemcisinde uzantı kaynaklarını (MCP sunucuları, eğik çizgi komutları, beceriler, kancalar ve eklentiler) veya AGENTS.md gibi talimat dosyalarını yapılandırırken kullanın. Bir kullanıcı bu uzantı mekanizmalarının nasıl ekleneceğini, düzenleneceğini veya yapılandırılacağını sorduğunda geçerlidir.";
      } else if (clean.startsWith("Build, run, inspect, and lightly automate iOS")) {
        modified = "ios-simulator MCP araçlarıyla iOS simülatör uygulamalarını derleyin, çalıştırın, denetleyin ve kolayca otomatikleştirin.";
      } else if (clean.startsWith("Build, run, inspect, and lightly automate Android")) {
        modified = "android-emulator MCP araçlarıyla Android emülatör uygulamalarını derleyin, çalıştırın, denetleyin ve kolayca otomatikleştirin.";
      } else if (clean.startsWith("Save 10% annually")) {
        modified = clean.replace("Save 10% annually", "Yıllık %10 indirim").replace("From", "Başlangıç:").replace("/month", "/ ay").replace("/ay", "/ ay");
      } else if (clean.startsWith("Comprehensive DOCX") || clean.startsWith("Revizyonlar, yorumlar")) {
        modified = "Revizyonlar, yorumlar, biçimlendirme koruma ve metin çıkarma desteğiyle kapsamlı DOCX belgesi oluşturma, düzenleme ve analiz yetenekleri. Şablon tabanlı üretim ve format dönüştürmeyi destekler.";
      } else if (clean.startsWith("Professional PDF") || clean.startsWith("4 özel iş akışına")) {
        modified = "4 özel iş akışına sahip profesyonel PDF işleme araç seti: Typst/ReportLab ile yayın kalitesinde PDF üretimi, HTML/CSS tuvali ile görsel belge biçimlendirme, LaTeX ile akademik makaleler ve PyMuPDF/pdfplumber ile programatik düzenleme. Akıllı yönlendirme, format doğrulama ve otomatik kalite kontrolleri içerir.";
      } else if (clean.startsWith("PowerPoint (.pptx)") || clean.startsWith("PowerPoint ( .pptx )")) {
        modified = "PowerPoint (.pptx) sunum oluşturma, biçimlendirme ve düzenleme yetenekleri. Sıfırdan veya taslaklardan sunum hazırlama, mevcut slaytları düzenleme ve metin/not çıkarma işlemlerini kapsar.";
      } else if (clean.startsWith("Advanced spreadsheet") || clean.startsWith("Veri analizi, formüller")) {
        modified = "Veri analizi, formüller ve grafiklerle Excel (.xlsx, .xlsm, .csv) için gelişmiş elektronik tablo işleme yetenekleri. Sıfırdan çalışma kitapları oluşturma, mevcut tabloları düzenleme, veri analizi ve formül hesaplamalarını kapsar.";
      } else if (clean.startsWith("Create or update ZCode plugin")) {
        modified = "ZCode eklenti kaynak kodunu ve yerel bir test mağazasını oluşturun veya güncelleyin; ardından kullanıcıya mağazayı ekleme, eklentiyi yükleme veya güncelleme ve uygulamada deneme konusunda rehberlik edin.";
      } else if (clean.startsWith("Discover available Azure OpenAI")) {
        modified = "Bölgeler ve abonelikler genelinde kullanılabilir Azure OpenAI model kapasitesini keşfeder. Kota sınırlarını analiz eder ve en uygun dağıtım konumlarını önerir.";
      } else if (clean.startsWith("Interactive guided deployment flow")) {
        modified = "Tam özelleştirme kontrolüyle Azure OpenAI modelleri için etkileşimli rehberli dağıtım akışı. Model sürümü, SKU, kapasite ve içerik filtreleme ilkesi seçimini sağlar.";
      } else if (clean.startsWith("Unified Azure OpenAI model deployment")) {
        modified = "Akıllı amaç tabanlı yönlendirme ile birleşik Azure OpenAI model dağıtım yeteneği. Hem hızlı ön ayarlı hem de tam özelleştirilmiş dağıtımları yönetir.";
      } else if (clean.startsWith("Fine-tune models on Microsoft Foundry")) {
        modified = "SFT, DPO veya RFT kullanarak Microsoft Foundry üzerinde modelleri ince ayarlar (fine-tune). Veri kümesi hazırlama, eğitim işi gönderme, değerlendirme ve dağıtımı kapsar.";
      } else if (clean.startsWith("Build, deploy, evaluate, optimize, fine-tune, and manage Microsoft Foundry")) {
        modified = "Microsoft Foundry ajanlarını, modellerini ve kaynaklarını uçtan uca derleyin, dağıtın, değerlendirin, optimize edin, ince ayar yapın ve yönetin.";
      } else if (clean.startsWith("Smart deployment of Azure OpenAI")) {
        modified = "Kullanılabilir tüm bölgelerdeki kapasiteyi analiz ederek Azure OpenAI modellerini en uygun bölgelere akıllıca dağıtır. Kapasite mevcut olduğunda geçerli bölgeyi tercih eder.";
      } else if (clean.startsWith("Unified user & permission") || clean.startsWith("Unified seat & permission") || clean.startsWith("Unified user and permission") || clean.startsWith("Unified kullanıcı &")) {
        modified = "Birleşik kullanıcı ve yetki yönetimi";
      } else if (clean.includes("emÃ¼lat") || clean.includes("em\u00c3\u00bc")) {
        modified = "Android emülatörlerini yönetme, başlatma ve cihaz kontrolü için geliştirici araçları.";
      } else if (clean.includes("MasaÃ¼stÃ¼") || clean.includes("Masa\u00c3\u00bc")) {
        modified = "Masaüstü için yerleşik tarayıcı otomasyonu çalışma ortamı ve rehberlik.";
      } else if (clean.includes("DOCX") && (clean.includes("oluÅŸ") || clean.includes("olu\u00c3"))) {
        modified = "Yerleşik DOCX ve PDF belge oluşturma becerileri.";
      } else if (clean.includes("simÃ¼lat") || clean.includes("sim\u00c3\u00bc")) {
        modified = "iOS simülatörlerini yönetme, test etme ve arayüz denetimi araçları.";
      }
      if (modified.includes("per kullanıcı/ay") || modified.includes("per user/month") || modified.includes("per seat/month")) {
        modified = modified.replace("per kullanıcı/ay", "/ kullanıcı / ay").replace("per user/month", "/ kullanıcı / ay").replace("per seat/month", "/ kullanıcı / ay");
      }
      if (modified.includes("Credits / week") || modified.includes("Credits/week")) {
        modified = modified.replace("Credits / week", "Kredi / hafta").replace("Credits/week", "Kredi / hafta");
      }
      if (modified !== raw && n.nodeValue !== modified) n.nodeValue = modified;
    } else if (n.nodeType === 1) {
      if (n.tagName === "SCRIPT" || n.tagName === "STYLE") return;
      if (n.placeholder && DOM_MAP[n.placeholder.trim()]) {
        let pv = DOM_MAP[n.placeholder.trim()];
        if (n.placeholder !== pv) n.placeholder = pv;
      }
      if (n.title && DOM_MAP[n.title.trim()]) {
        let tv = DOM_MAP[n.title.trim()];
        if (n.title !== tv) n.title = tv;
      }
      if (n.getAttribute && n.getAttribute("aria-label")) {
        const aria = n.getAttribute("aria-label").trim();
        if (DOM_MAP[aria] && n.getAttribute("aria-label") !== DOM_MAP[aria]) {
          n.setAttribute("aria-label", DOM_MAP[aria]);
        }
      }
      for (let c = n.firstChild; c; c = c.nextSibling) {
        translateNode(c);
      }
    }
  }

  function safeTranslate(root) {
    if (isTranslating || !root) return;
    isTranslating = true;
    try {
      translateNode(root);
    } finally {
      isTranslating = false;
    }
  }

  if (document.body) safeTranslate(document.body);

  const obs = new MutationObserver(mutations => {
    if (isTranslating) return;
    for (const m of mutations) {
      if (m.type === "childList") {
        for (let i = 0; i < m.addedNodes.length; i++) {
          safeTranslate(m.addedNodes[i]);
        }
      }
    }
  });

  obs.observe(document.documentElement, {
    childList: true,
    subtree: true
  });
})();
</script>"""
    return html_content.replace("</body>", dom_script + "\n</body>")


def rebuild_asar(source_asar_path, dest_asar_path, modified_files_map):
    print("Rebuilding ASAR...")
    with open(source_asar_path, "rb") as f_src:
        header, base_offset, str_len = parse_asar_header(f_src)

        file_list = []
        def collect(node, parts):
            if "files" in node:
                for name, child in node["files"].items():
                    collect(child, parts + [name])
            else:
                p_str = "/".join(parts)
                file_list.append((p_str, parts, node))

        collect(header, [])

        sorted_files = []
        for p_str, parts, node in file_list:
            if "offset" in node:
                sorted_files.append((int(node["offset"]), p_str, parts, node))
        sorted_files.sort(key=lambda x: x[0])

        new_header = json.loads(json.dumps(header))
        new_payload = bytearray()
        current_offset = 0

        for orig_offset, p_str, parts, orig_node in sorted_files:
            h_node = find_node(new_header, parts)
            if p_str in modified_files_map:
                data = modified_files_map[p_str]
            else:
                data = extract_file(f_src, orig_node, base_offset)

            size = len(data)
            h_node["offset"] = str(current_offset)
            h_node["size"] = size
            new_payload.extend(data)
            current_offset += size

        new_json_str = json.dumps(new_header, separators=(",", ":"))
        new_json_bytes = new_json_str.encode("utf-8")

        pad = (4 - (len(new_json_bytes) % 4)) % 4
        padded_json_bytes = new_json_bytes + (b"\x00" * pad)
        padded_len = len(padded_json_bytes)
        raw_json_len = len(new_json_bytes)

        with open(dest_asar_path, "wb") as f_out:
            f_out.write(struct.pack("<IIII", 4, 8 + padded_len, 4 + padded_len, raw_json_len))
            f_out.write(padded_json_bytes)
            f_out.write(new_payload)

        print(f"ASAR rebuilt successfully: {dest_asar_path} ({os.path.getsize(dest_asar_path)} bytes)")

def main():
    print("Reading original ASAR and dictionary...")
    with open(DICT_PATH, "r", encoding="utf-8") as f:
        tr_dict = json.load(f)

    with open(ORIG_ASAR, "rb") as f_src:
        header, base_offset, str_len = parse_asar_header(f_src)
        targets = find_target_paths(header, f_src, base_offset)
        print("Dynamic targets identified:")
        for k, v in targets.items():
            print(f"  {k}: {'/'.join(v)}")

        intl_orig = extract_file(f_src, find_node(header, targets["intl"]), base_offset).decode("utf-8")
        styles_orig = extract_file(f_src, find_node(header, targets["styles"]), base_offset).decode("utf-8")
        usage_orig = extract_file(f_src, find_node(header, targets["usage_parts"]), base_offset).decode("utf-8")
        menu_orig = extract_file(f_src, find_node(header, targets["menu"]), base_offset).decode("utf-8")
        main_orig = extract_file(f_src, find_node(header, targets["main"]), base_offset).decode("utf-8")
        html_orig = extract_file(f_src, find_node(header, targets["html"]), base_offset).decode("utf-8")
        resource_html_orig = extract_file(f_src, find_node(header, targets["resource_html"]), base_offset).decode("utf-8")
        validation_orig = extract_file(f_src, find_node(header, targets["validation"]), base_offset).decode("utf-8") if "validation" in targets else None

    print("Applying patches in memory...")
    intl_patched = patch_intl(intl_orig, tr_dict)
    styles_patched = patch_styles(styles_orig)
    usage_patched = patch_usage_parts(usage_orig)
    menu_patched = patch_menu(menu_orig)
    main_patched = patch_main(main_orig)
    html_patched = patch_html(html_orig)
    resource_html_patched = patch_resource_html(resource_html_orig)

    modified_files = {
        "/".join(targets["intl"]): intl_patched.encode("utf-8"),
        "/".join(targets["styles"]): styles_patched.encode("utf-8"),
        "/".join(targets["usage_parts"]): usage_patched.encode("utf-8"),
        "/".join(targets["menu"]): menu_patched.encode("utf-8"),
        "/".join(targets["main"]): main_patched.encode("utf-8"),
        "/".join(targets["html"]): html_patched.encode("utf-8"),
        "/".join(targets["resource_html"]): resource_html_patched.encode("utf-8"),
    }
    if validation_orig is not None:
        validation_patched = patch_validation(validation_orig)
        modified_files["/".join(targets["validation"])] = validation_patched.encode("utf-8")

    rebuild_asar(ORIG_ASAR, PATCHED_ASAR, modified_files)

    print("\nVerifying rebuilt ASAR by reading back modified files...")
    with open(PATCHED_ASAR, "rb") as f_check:
        h_check, b_check, s_check = parse_asar_header(f_check)
        for k, v in targets.items():
            p_str = "/".join(v)
            node = find_node(h_check, v)
            assert node is not None, f"Node {p_str} not found in check!"
            data = extract_file(f_check, node, b_check)
            assert len(data) == len(modified_files[p_str]), f"Size mismatch for {p_str}"
            print(f"  Verified {k}: {len(data)} bytes")

    print("\n>>> REBUILD AND INTEGRITY VERIFICATION 100% SUCCESSFUL! <<<")

if __name__ == "__main__":
    main()
