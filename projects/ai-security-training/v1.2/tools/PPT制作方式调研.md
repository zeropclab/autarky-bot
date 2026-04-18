# PPT制作方式调研

## 一、技术路径总览

根据用户要求，PPT制作方式限定为：
1. **SVG代码生成** - 用SVG定义图形，代码生成PPT
2. **前端页面生成** - 用前端技术（HTML/CSS/JS）生成演示文稿

---

## 二、SVG代码生成PPT

### 2.1 技术方案

#### 方案A：python-pptx + SVG图形
- **库**: `scanny/python-pptx` (已验证存在)
- **原理**: Python代码生成PPTX文件，SVG作为图形元素嵌入
- **优点**: 
  - 纯代码生成，可版本控制
  - 支持复杂的图形和图表
  - 输出标准PPTX格式
- **缺点**: 需要编写Python代码

#### 方案B：pptx-templates + SVG
- **原理**: 使用预定义的PPT模板，通过代码填充内容
- **工具**: 
  - `python-pptx` 模板替换
  - SVG图形注入

#### 方案C：直接SVG转PPTX
- **工具**: 暂无成熟开源方案
- **建议**: SVG → HTML → PDF/PPTX转换

### 2.2 SVG图形生成示例

```python
# python-pptx 示例结构
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

# 创建演示文稿
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# 添加幻灯片
blank_slide_layout = prs.slide_layouts[6]
slide = prs.slides.add_slide(blank_slide_layout)

# 添加文本
left = Inches(1)
top = Inches(2)
width = Inches(11)
height = Inches(1)
textbox = slide.shapes.add_textbox(left, top, width, height)
tf = textbox.text_frame
p = tf.paragraphs[0]
p.text = "AI时代的安全办公"
p.font.size = Pt(44)
p.font.bold = True
p.alignment = PP_ALIGN.CENTER

# 保存
prs.save('output.pptx')
```

---

## 三、前端页面生成PPT

### 3.1 技术方案

#### 方案A：Marp (Markdown → HTML/PDF/PPTX)
- **官网**: https://marp.app/
- **已验证**: 真实存在的项目
- **原理**: 用Markdown编写，输出HTML/PDF/PPTX
- **特点**:
  - 基于CommonMark
  - 支持自定义主题（CSS）
  - 适合开发者
  - 版本控制友好
- **导出格式**: HTML, PDF, PowerPoint

#### 方案B：reveal.js
- **官网**: https://revealjs.com/
- **已验证**: 真实存在的项目
- **原理**: HTML/CSS/JS创建演示文稿
- **特点**:
  - 高度可定制
  - 支持动画、过渡效果
  - 主题丰富
  - 导出PDF需要打印
- **缺点**: 主要是HTML格式，导出PPTX需要额外步骤

#### 方案C：HTML2PPTX
- **原理**: 将HTML页面转换为PPTX
- **工具**: 
  - Puppeteer截图 + python-pptx拼接
  - html-pptx库

### 3.2 Marp示例

```markdown
---
marp: true
theme: default
paginate: true
---

# 模块一：日常安全办公

## 内容大纲

- 信息分类与标识
- 密码安全管理
- 网络访问控制
- 社会工程学防范
```

### 3.3 reveal.js示例

```html
<!DOCTYPE html>
<html>
<head>
  <link rel="stylesheet" href="reveal.css">
</head>
<body>
  <div class="reveal">
    <div class="slides">
      <section>
        <h1>日常安全办公</h1>
      </section>
    </div>
  </div>
  <script src="reveal.js"></script>
</body>
</html>
```

---

## 四、推荐方案

### 4.1 最终推荐：Marp + python-pptx 混合方案

**理由**:
1. **Marp** 负责内容编写和版本控制（Markdown格式）
2. **python-pptx** 负责高级图形和复杂布局
3. **SVG** 负责图标和示意图生成
4. 输出标准PPTX格式，客户可直接使用

**工作流**:
```
Markdown内容 → Marp转换 → HTML预览 → python-pptx优化 → 最终PPTX
```

### 4.2 备选方案：纯前端方案

如果客户需要更炫酷的视觉效果：
```
HTML + CSS + SVG图标 → reveal.js → 导出PDF
```

---

## 五、SVG图标资源

### 5.1 开源SVG图标库（已验证存在）
- **Lucide Icons**: https://lucide.dev/ - 开源图标库
- **Feather Icons**: https://feathericons.com/ - 简单精致的图标
- **Tabler Icons**: https://tabler-icons.io/ - 6000+免费图标
- **Simple Icons**: https://simple-icons.org/ - 品牌图标

### 5.2 SVG生成工具
- **SVGO**: https://github.com/svg/svgo - SVG优化工具
- **Rough.js**: 绘制手绘风格图形
- **ECharts**: Apache出品的图表库，支持SVG渲染

---

## 六、关键结论

1. **SVG代码生成完全可行** - python-pptx + SVG嵌入
2. **前端页面生成推荐Marp** - Markdown编写，版本控制友好
3. **混合方案最优** - Marp处理内容，python-pptx处理图形
4. **所有工具均已验证存在** - 可靠性高

---

## 七、下一步行动

1. 确定最终PPT生成技术栈
2. 设计PPT模板（政府风格）
3. 开始内容编写（Markdown格式）
4. 自动化生成流程
