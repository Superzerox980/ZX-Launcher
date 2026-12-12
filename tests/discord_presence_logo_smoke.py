"""Check that FN and Fast Client Rich Presence use the intended uploaded brand artwork."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
base = root / "app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/aerix/discord"
src = (base / "AerixDiscordPresence.kt").read_text()
url = re.search(r'const val FN_LOGO_URL\s*=\s*\n?\s*"([^"]+)"', src).group(1)
assert url == ("https://raw.githubusercontent.com/rtxfahim/FN-Launcher/"
               "fahimnodes-branding/All-fn-logo.png")
fast_url = re.search(r'const val FAST_CLIENT_LOGO_URL\s*=\s*"([^"]+)"', src).group(1)
assert fast_url == ("https://raw.githubusercontent.com/rtxfahim/FN-Launcher/"
                    "fahimnodes-branding/First-client.jpg")

uploaded = (root / "First-client.jpg").read_bytes()
assert len(uploaded) > 100_000
first_client_block = src.split("usingFastClient -> {", 1)[1].split("validServerIcon != null -> {", 1)[0]
assert 'assets.put("large_image", FAST_CLIENT_LOGO_URL)' in first_client_block
assert 'assets.put("small_image", validServerIcon)' in first_client_block
assert "activeModpackIconUrl" not in first_client_block
assert "FAST_CLIENT_LOGO_URL" in src

activity = src.split("private fun sendActivity()", 1)[1].split("private fun send(frame:", 1)[0]
assert 'assets.put("large_image", FAST_CLIENT_LOGO_URL)' in activity
assert 'if (usingFastClient) FAHIMNODES_WEBSITE_URL' in activity

preview = (base / "AerixDiscordPresenceCard.kt").read_text().split("fun DiscordRichPresenceLivePreview", 1)[1]
assert 'painterResource(R.drawable.fn_app_logo)' in preview
print("FN and First Client Discord Rich Presence artwork checks passed")
