# -*- coding: utf-8 -*-
"""把 OBJ 里的四边形/多边形面三角化。

SlashBlade 的 WavefrontObject 解析器只处理三角面（f 三个索引），
遇到四边形会失败，整个模型加载不出来。

用法：python triangulate_obj.py <obj 路径>
原地改写，转换前自动备份 .bak。
"""

import re
import shutil
import sys
from pathlib import Path


def triangulate_face(parts):
    """扇形三角化：把 n 边形拆成 n-2 个三角形，保持 v/vt/vn 原样。"""
    tris = []
    for i in range(1, len(parts) - 1):
        tris.append([parts[0], parts[i], parts[i + 1]])
    return tris


def main(path: Path):
    backup = path.with_suffix(path.suffix + ".bak")
    shutil.copy2(path, backup)

    out = []
    quad = ngon = 0
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.startswith("f "):
            out.append(line)
            continue
        parts = line.split()[1:]
        if len(parts) == 3:
            out.append(line)
            continue
        if len(parts) == 4:
            quad += 1
        else:
            ngon += 1
        for tri in triangulate_face(parts):
            out.append("f " + " ".join(tri))

    path.write_text("\n".join(out) + "\n", encoding="utf-8")

    text = path.read_text(encoding="utf-8", errors="replace")
    tri_after = sum(1 for l in text.splitlines() if l.startswith("f ") and len(l.split()) == 4)
    print(f"converted: quad={quad} ngon={ngon}")
    print(f"after: f lines={sum(1 for l in text.splitlines() if l.startswith('f '))}  tris={tri_after}")
    print(f"backup: {backup}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
