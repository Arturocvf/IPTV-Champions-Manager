from dataclasses import dataclass


@dataclass
class Channel:
    name: str
    url: str
    group: str = ""
    tvg_id: str = ""
    tvg_name: str = ""


def parse_m3u(lines):

    channels = []

    info = None

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if line.startswith("#EXTINF"):

            info = line

        elif info and not line.startswith("#"):

            name = info.split(",")[-1].strip()

            group = ""

            tvg_id = ""

            tvg_name = ""

            if 'group-title="' in info:
                group = info.split('group-title="')[1].split('"')[0]

            if 'tvg-id="' in info:
                tvg_id = info.split('tvg-id="')[1].split('"')[0]

            if 'tvg-name="' in info:
                tvg_name = info.split('tvg-name="')[1].split('"')[0]

            channels.append(
                Channel(
                    name=name,
                    url=line,
                    group=group,
                    tvg_id=tvg_id,
                    tvg_name=tvg_name
                )
            )

            info = None

    return channels