# -*- coding: utf-8 -*-
r"""
把 GitHub Release 里下载的分片合并回原文件。

用法：
1. 从 https://github.com/orange051020/yimei-zhiguang-ops/releases/tag/media-assets
   下载所有 part-*.bin 到同一个文件夹（例：D:\parts）
2. python merge_release_parts.py D:\parts D:\restored
3. 按提示核对文件大小与 md5

兼容两种命名：part-ymzip_003.bin（Release下载）、1127_000.part（本地切分）。
"""
import os, sys, hashlib, re

MAP = {
    '1127':  ('11月27日.mp4',              '视频成片', 72.2),
    'ymzip': ('伊美.zip',                  '素材压缩包', 963.9),
    'z1103': ('1103.zip',                  '素材压缩包', 374.7),
    'z1124': ('2026.11.24.zip',            '素材压缩包', 114.8),
    'm6490': ('IMG_6490.MOV',              '原始视频', 142.4),
    'm2647a':('MVI_2647.MP4',              '原始视频', 116.8),
    'm2647b':('MVI_2647.MP4.baiduyun.p.downloading', '未完成下载', 116.8),
    'm2647c':('MVI_2647(1).MP4',           '原始视频副本', 116.8),
    'c0757a':('C0757.MP4',                 '原始视频', 108.0),
    'c0757b':('C0757.MP4',                 '原始视频副本', 108.0),
    'm6480': ('IMG_6480.MOV',              '原始视频', 106.0),
}

def parse(f):
    """返回 (tag, idx) 或 None"""
    m = re.match(r'part-(.+)[_-](\d+)\.bin$', f)
    if m: return m.group(1), int(m.group(2))
    m = re.match(r'(.+)_(\d+)\.part$', f)
    if m: return m.group(1), int(m.group(2))
    return None

def main():
    src = sys.argv[1] if len(sys.argv) > 1 else '.'
    dst = sys.argv[2] if len(sys.argv) > 2 else './restored'
    os.makedirs(dst, exist_ok=True)
    groups = {}
    for f in os.listdir(src):
        p = parse(f)
        if not p: continue
        tag, idx = p
        groups.setdefault(tag, []).append((idx, os.path.join(src, f)))

    if not groups:
        print('未找到任何分片。请确认目录', src)
        return

    for tag, parts in sorted(groups.items()):
        parts.sort()
        name, kind, expect_mb = MAP.get(tag, (tag + '.bin', '未知', 0))
        out = os.path.join(dst, name)
        h = hashlib.md5()
        with open(out, 'wb') as w:
            for idx, p in parts:
                with open(p, 'rb') as r:
                    data = r.read()
                    w.write(data)
                    h.update(data)
        size = os.path.getsize(out)
        print('%s -> %s | %d parts | %.1f MB (expect %.1f) | md5 %s' % (
            tag, out, len(parts), size / 1024 / 1024, expect_mb, h.hexdigest()))

if __name__ == '__main__':
    main()
