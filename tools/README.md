# tools

## triangulate_obj.py

把 OBJ 的四边形/多边形面三角化。

**为什么需要**：SlashBlade 的 `WavefrontObject` 解析器只处理三角形。
模型里只要有一个四边形，解析就会失败，表现出来是**模型完全不渲染，且不报错**。

```bash
python triangulate_obj.py path/to/model.obj
```

原地改写，并在旁边留一个 `.bak`（记得在打包前删掉，别让它进 jar）。

> 这个脚本是辅助工具，不是某次模型修复的"功臣"——那次的三角化是手工完成的。
