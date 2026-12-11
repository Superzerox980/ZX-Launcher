"""Check that Discord Rich Presence uses the uploaded FN logo in both modes."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
base = root / 'app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/aerix/discord'
src = (base / 'AerixDiscordPresence.kt').read_text()
url = re.search(r'const val FN_LOGO_URL\\s*=\\s*"([^"]+)"', src).group(1)
assert url == ('https://raw.githubusercontent.com/rtxfahim/FN-Launcher/'
               'fahimnodes-branding/All-fn-logo.png')

logo = (root / 'All-fn-logo.png').read_bytes()
drawable_logo = (root / 'app_pojavlauncher/src/main/res/drawable-nodpi/aerix_logo.png').read_bytes()
assert logo == drawable_logo

activity = src.split('private fun sendActivity()', 1)[1].split('private fun send(frame:', 1)[0]
assets, links = activity.split('val assets = JSONObject()', 1)[1].split('if (clickable) {', 1)
assert 'assets.put("large_image", clientLogoUrl)' in assets
assert 'assets.put("small_image", clientLogoUrl)' in assets
assert 'FN_LOGO_URL' in src
assert 'activity.put("assets", assets)' in links

preview = (base / 'AerixDiscordPresenceCard.kt').read_text().split('fun DiscordRichPresenceLivePreview', 1)[1]
assert 'painterResource(R.drawable.aerix_logo)' in preview
print('FN Discord presence logo wiring passed')
