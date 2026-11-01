"""Line-drawing icons (48x48 grid) shown in a grey circle under each story's sub-headline."""
ICONS = {
 "rate_up": '<circle cx="14" cy="16" r="4"/><circle cx="28" cy="32" r="4"/><line x1="30" y1="12" x2="12" y2="36"/><line x1="39" y1="36" x2="39" y2="12"/><polyline points="34,17 39,12 44,17"/>',
 "rate_down": '<circle cx="14" cy="16" r="4"/><circle cx="28" cy="32" r="4"/><line x1="30" y1="12" x2="12" y2="36"/><line x1="39" y1="12" x2="39" y2="36"/><polyline points="34,31 39,36 44,31"/>',
 "rupee": '<path d="M15 12h18M15 19h18M15 12h6a7 7 0 0 1 0 14h-6l14 12"/>',
 "shopping_bag": '<path d="M12 18h24l-2 20H14z"/><path d="M19 18v-4a5 5 0 0 1 10 0v4"/>',
 "price_tag": '<path d="M24 9h13v13L22 37 9 24z"/><circle cx="31" cy="15" r="2.5"/>',
 "wheat": '<line x1="24" y1="40" x2="24" y2="10"/><path d="M24 16c-6-1-8-6-8-6 6 0 8 3 8 6zM24 16c6-1 8-6 8-6-6 0-8 3-8 6zM24 24c-6-1-8-6-8-6 6 0 8 3 8 6zM24 24c6-1 8-6 8-6-6 0-8 3-8 6zM24 32c-6-1-8-6-8-6 6 0 8 3 8 6zM24 32c6-1 8-6 8-6-6 0-8 3-8 6z"/>',
 "basket": '<path d="M9 20h30l-4 16H13z"/><path d="M16 20l6-9M32 20l-6-9"/><path d="M19 25v7M24 25v7M29 25v7"/>',
 "bed": '<path d="M8 34V14M8 26h32v8M40 26v-4a4 4 0 0 0-4-4H22v8"/><circle cx="15" cy="21" r="3"/>',
 "suitcase": '<rect x="10" y="16" width="28" height="20" rx="3"/><path d="M19 16v-4h10v4M10 24h28"/>',
 "plane": '<path d="M24 8c2 0 3 2 3 4v8l12 7v4l-12-3v6l4 3v3l-7-2-7 2v-3l4-3v-6l-12 3v-4l12-7v-8c0-2 1-4 3-4z"/>',
 "flame": '<path d="M24 40c-7 0-11-5-11-11 0-7 6-10 7-17 4 3 6 6 6 10 2-1 3-3 3-5 4 3 6 7 6 12 0 6-4 11-11 11z"/><path d="M24 40c-3 0-5-2-5-5 0-3 3-5 4-8 3 2 6 5 6 8s-2 5-5 5z"/>',
 "bricks": '<rect x="9" y="12" width="30" height="24"/><path d="M9 20h30M9 28h30M19 12v8M29 20v8M19 28v8"/>',
 "car": '<path d="M9 30v-6l4-8h22l4 8v6z"/><path d="M13 24h22"/><circle cx="16" cy="32" r="3"/><circle cx="32" cy="32" r="3"/>',
 "buildings": '<path d="M10 38V18h10v20M20 38V10h12v28M32 38V22h7v16M7 38h35"/><path d="M24 15h4M24 21h4M24 27h4M13 23h4M13 29h4"/>',
 "crane": '<path d="M14 40V10h24M14 16l6-6M38 10v8M10 40h12"/><rect x="34" y="18" width="8" height="6"/>',
 "office": '<rect x="14" y="8" width="20" height="32"/><path d="M19 14h3M26 14h3M19 20h3M26 20h3M19 26h3M26 26h3M22 40v-6h4v6"/>',
 "house": '<path d="M9 22L24 10l15 12M13 19v19h22V19"/><path d="M21 38V28h6v10"/>',
 "key": '<circle cx="16" cy="24" r="6"/><path d="M22 24h18M34 24v6M39 24v4"/>',
 "document": '<path d="M13 8h16l7 7v25H13z"/><path d="M29 8v7h7M18 22h12M18 28h12M18 34h8"/>',
 "shield": '<path d="M24 8l13 5v9c0 9-6 15-13 18-7-3-13-9-13-18v-9z"/><path d="M18 24l4 4 8-8"/>',
 "map_pin": '<path d="M24 40s-11-11-11-19a11 11 0 0 1 22 0c0 8-11 19-11 19z"/><circle cx="24" cy="21" r="4"/>',
 "chart_up": '<path d="M8 38h32M8 38V10"/><polyline points="12,32 20,24 26,28 38,14"/><polyline points="32,14 38,14 38,20"/>',
 "chart_down": '<path d="M8 38h32M8 38V10"/><polyline points="12,14 20,22 26,18 38,32"/><polyline points="32,32 38,32 38,26"/>',
 "stairs_up": '<path d="M8 38h8v-8h8v-8h8v-8h8"/><polyline points="31,9 39,9 39,17"/>',
 "metro": '<rect x="13" y="8" width="22" height="26" rx="5"/><path d="M13 22h22"/><circle cx="18" cy="28" r="1.5"/><circle cx="30" cy="28" r="1.5"/><path d="M17 34l-4 6M31 34l4 6"/>',
 "diamond": '<path d="M10 18l6-8h16l6 8-14 20z"/><path d="M10 18h28M20 10l-4 8 8 20 8-20-4-8"/>',
 "people": '<circle cx="18" cy="17" r="5"/><circle cx="32" cy="19" r="4"/><path d="M8 38c0-7 4-12 10-12s10 5 10 12M28 38c0-5 2-9 5-10 4 1 7 5 7 10"/>',
 "calendar": '<rect x="9" y="12" width="30" height="27" rx="2"/><path d="M9 20h30M17 8v8M31 8v8"/>',
 "magnifier": '<circle cx="21" cy="21" r="10"/><path d="M28.5 28.5L39 39"/>',
 "factory": '<path d="M8 38V22l9 6v-6l9 6v-6l9 6V10h5v28z"/>',
 "phone": '<rect x="16" y="8" width="16" height="32" rx="3"/><path d="M22 35h4"/>',
 "megaphone": '<path d="M10 20v8h6l14 8V12l-14 8z"/><path d="M16 28l2 8h4l-2-8M35 19c2 2 2 8 0 10"/>',
 "fuel_pump": '<rect x="11" y="10" width="16" height="28"/><path d="M11 20h16M27 18h4l4 4v12a2 2 0 0 1-4 0v-6h-4"/>',
 "globe": '<circle cx="24" cy="24" r="14"/><path d="M10 24h28M24 10c5 4 5 24 0 28M24 10c-5 4-5 24 0 28"/>',
 "newspaper": '<rect x="9" y="11" width="30" height="26" rx="2"/><path d="M14 17h20M14 23h8M14 29h8M26 23h8v6h-8z"/>',
 "bank": '<path d="M8 18L24 9l16 9zM10 38h28M12 22v12M20 22v12M28 22v12M36 22v12"/>',
}
# Tag keywords → icon, used when a shift has no 'icon' field.
FALLBACK = [("financ", "rate_up"), ("bank", "bank"), ("rate", "rate_up"), ("retail", "shopping_bag"), ("fashion", "shopping_bag"),
            ("fmcg", "basket"), ("food", "basket"), ("travel", "suitcase"), ("hotel", "bed"), ("hospitality", "bed"),
            ("building material", "bricks"), ("home &", "bricks"), ("auto", "car"), ("mobility", "car"), ("infra", "metro"),
            ("airport", "plane"), ("supply", "crane"), ("launch", "crane"), ("luxury", "diamond"), ("commercial", "office"),
            ("office", "office"), ("redevelop", "shield"), ("policy", "document"), ("mumbai", "document"), ("pune", "stairs_up"),
            ("south", "map_pin"), ("chennai", "map_pin"), ("bengaluru", "map_pin"), ("hyderabad", "map_pin"), ("ncr", "map_pin"),
            ("kolkata", "map_pin"), ("thane", "map_pin"), ("navi mumbai", "plane"), ("demand", "chart_up"), ("price", "price_tag")]
K = "#0D0C0B"


def icon_for(s):
    name = s.get("icon")
    if name in ICONS:
        return name
    t = (s.get("tag", "") + " " + s.get("headline", "")).lower()
    for k, v in FALLBACK:
        if k in t:
            return v
    return "magnifier"


def badge(s, size=84, bg="#D9D9D9"):
    name = icon_for(s)
    return (f'<svg class="badge" width="{size}" height="{size}" viewBox="0 0 48 48" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{name.replace("_", " ")}">'
            f'<circle cx="24" cy="24" r="24" fill="{bg}"/>'
            f'<g transform="translate(24 24) scale(.68) translate(-24 -24)" fill="none" stroke="{K}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g></svg>')
