# Three.js 浏览器小游戏模板

一个用基础几何体生成场景的 Three.js 小型收集游戏。没有模型、贴图、音频或后端；HUD 使用 HTML/CSS。运行依赖只有 Three.js，Vite 只负责开发和生产构建。

## 环境

- Node.js `^20.19.0` 或 `>=22.12.0`
- npm

## 运行与构建

```bash
npm install
npm run dev
npm run build
npm run preview
```

开发地址由 Vite 输出。`npm run build` 将静态网站写到 `dist/`；部署时上传 `dist/`，不要上传 `node_modules/`。

## 操作

- 桌面：WASD 或方向键移动。
- 触屏：按住左下角的方向按钮移动。
- 收集全部 6 枚能量晶体后可重新开始。

## 包体说明

项目源码目录、`node_modules/` 和部署用 `dist/` 是不同口径。Three.js 由 Vite 打包进本地构建文件；若自行改用 CDN import map，应把 CDN 下载列入首次加载依赖。模板本身不含外部美术或音频资源，所以包体主要由 JavaScript、CSS 和所选运行依赖决定。

## 目录

```text
index.html
src/
  main.js     # Three.js 场景、相机、渲染循环
  game.js     # 移动、收集、计分和重开
  input.js    # 键盘与触屏输入
  style.css   # HUD 和响应式布局
vite.config.js
package.json
```
