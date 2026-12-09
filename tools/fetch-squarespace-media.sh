#!/usr/bin/env bash
# One-time copy of the old Squarespace site's images and video into assets/.
# Files already present are skipped. Failures are reported but don't stop the publish.
set -u
IMG=assets/img; VID=assets/video
mkdir -p "$IMG" "$VID"
CDN=https://images.squarespace-cdn.com/content/v1

get() { # name url
  local out="$IMG/$1.webp"
  if [ -s "$out" ]; then echo "have $out"; return; fi
  if curl -fsSL -H "Accept: image/webp,image/*" -o "$out" "$2"; then
    echo "saved $out ($(stat -c%s "$out") bytes)"
  else
    echo "::warning::could not save $1 from $2"; rm -f "$out"
  fi
}

get logo        "$CDN/61f1903fe7cfed0a497c4ff0/d21dc60f-fba1-4d30-ae16-16ac163aba35/SR_Logo.png?format=500w"
get hero        "$CDN/61f1903fe7cfed0a497c4ff0/1b30e082-a1c7-4d0c-9e36-ef63bf41d0c1/william-farlow-IevaZPwq0mw-unsplash.jpg?format=2500w"
get gosia       "$CDN/61f1903fe7cfed0a497c4ff0/ab1cc002-01dc-437b-8787-6644a3fc0444/WID_3637+copy.jpg?format=1500w"
get office      "$CDN/61f1903fe7cfed0a497c4ff0/cde37efe-eeca-4d19-8ecf-ca512a5155e7/vinoth-ragunathan-cvQ6wD3bPYE-unsplash.jpg?format=1500w"
get icon_scan   "$CDN/5ede5d5c4e1eb54d74680dd4/1592230716373-ZT0K3F4FT1OIRFNZ1MNL/Thrapy+copy+2.png?format=300w"
get icon_naturo "$CDN/5ede5d5c4e1eb54d74680dd4/1592230746331-7KHTZVVBPJJ1MBAAH1K3/Pills+copy+2.png?format=300w"
get icon_coach  "$CDN/5ede5d5c4e1eb54d74680dd4/1592229007961-LTP1A4QHMVOKZ5NPVPKQ/Coaching+copy.png?format=300w"
get icon_imf    "$CDN/5ede5d5c4e1eb54d74680dd4/1592230803772-L1ERE96JGOYEVC5MY5FY/Accupuncture+copy+2.png?format=300w"
get christian   "$CDN/61f1903fe7cfed0a497c4ff0/a4acdf21-ec01-40a2-854c-1d724266715f/Christian.jpeg?format=1500w"
get journey     "$CDN/5ec321c2af33de48734cc929/fbbf3ea4-50af-4722-8e53-3173298dae20/cover+image.jpg?format=2500w"
get demo        "$CDN/5ec321c2af33de48734cc929/34dc4fd1-2f27-429e-8ea2-67a209313f6a/imgg-demo-SZUz1hfg.png?format=1500w"

# Video: "How It Works: The Science of Frequency Scanning for Your Appointment"
VBASE=https://video.squarespace-cdn.com/content/v1/61f1903fe7cfed0a497c4ff0/2d2c09cc-a5b9-4064-a83c-1285d703f45f
if [ ! -s "$IMG/video-poster.webp" ]; then
  curl -fsSL -H "Accept: image/webp,image/*" -o "$IMG/video-poster.webp" "$VBASE/thumbnail" || { echo "::warning::no video poster"; rm -f "$IMG/video-poster.webp"; }
fi
if [ ! -s "$VID/how-it-works.mp4" ]; then
  REF="Referer: https://www.thewellness.center/"
  MASTER=$(curl -sSL -H "$REF" -A "Mozilla/5.0" "$VBASE/playlist.m3u8" 2>&1 || true)
  AUD=$(printf '%s\n' "$MASTER" | grep -o 'URI="[^"]*aac[^"]*"' | head -1 | sed 's/^URI="//; s/"$//')
  VIDURL=$(printf '%s\n' "$MASTER" | grep -E '^https://.*h264-1920' | head -1)
  [ -n "$VIDURL" ] || VIDURL=$(printf '%s\n' "$MASTER" | grep -E '^https://.*h264' | tail -1)
  echo "video playlist: ${VIDURL%%\?*}"; echo "audio playlist: ${AUD%%\?*}"
  ffmpeg -version | head -1
  OUT="$VID/how-it-works.mp4"
  for extra in "-extension_picky 0 -allowed_extensions ALL" "-allowed_extensions ALL" ""; do
    # shellcheck disable=SC2086
    if ffmpeg -nostdin -loglevel error -y \
         -headers "$REF"$'\r\n' $extra -i "$VIDURL" \
         -headers "$REF"$'\r\n' $extra -i "$AUD" \
         -map 0:v:0 -map 1:a:0 -c copy -bsf:a aac_adtstoasc -movflags +faststart "$OUT" 2> /tmp/ff.log; then
      echo "saved video ($(stat -c%s "$OUT") bytes) with options: ${extra:-none}"; rm -f tools/video-debug.txt; break
    fi
    echo "ffmpeg attempt with '${extra:-none}' failed:"; tail -5 /tmp/ff.log; rm -f "$OUT"
  done
  if [ ! -s "$OUT" ]; then
    echo "::warning::could not save the video"
    { echo "master playlist:"; printf '%s\n' "$MASTER" | head -20; echo; echo "ffmpeg:"; ffmpeg -version | head -1; cat /tmp/ff.log; } > tools/video-debug.txt 2>&1
  fi
fi
exit 0
