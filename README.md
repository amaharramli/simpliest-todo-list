# Simpliest Todo List

A minimal, zero-dependency todo list in a single HTML file — with **important task starring**, **filtering**, and **localStorage persistence**.

![Demo](https://img.shields.io/badge/demo-live-brightgreen) ![License](https://img.shields.io/badge/license-MIT-blue) ![Size](https://img.shields.io/badge/size-~6KB-lightgrey)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| ⭐ **Important tasks** | Star any task to mark it as high priority |
| 🔍 **Smart filters** | All / Active / Completed / ⭐ Important |
| 💾 **Auto-save** | Persists to `localStorage` — survives browser close |
| 📊 **Live stats** | Total, Active, Done, Important counters |
| 📱 **Responsive** | Works on mobile and desktop |
| ⚡ **Zero deps** | Single `~6 KB` HTML file — no build step |

---

## 🚀 Quick Start

### Option 1: Open directly
```bash
# Clone and open
git clone https://github.com/amaharramli/simpliest-todo-list.git
cd simpliest-todo-list
open example.html          # macOS
# xdg-open example.html    # Linux
# start example.html       # Windows
```

### Option 2: GitHub Pages (live demo)
1. Go to **Settings → Pages**
2. Source: **Deploy from branch** → `master` → `/ (root)`
3. Visit: `https://amaharramli.github.io/simpliest-todo-list/example.html`

---

## 🎯 Usage

| Action | How |
|--------|-----|
| Add task | Type + <kbd>Enter</kbd> or click **Add** |
| Complete | Click checkbox |
| Star/unstar | Click ⭐ button |
| Delete | Click 🗑️ button |
| Filter | Click tabs: **All / Active / Completed / ⭐ Important** |

---

## 🛠 Tech Stack

- **HTML5** + **CSS3** (embedded)
- **Vanilla JS** (ES6, embedded)
- **localStorage** for persistence
- No frameworks, no build tools, no dependencies

---

## 📁 Project Structure

```
simpliest-todo-list/
├── example.html    # The entire app (~200 lines)
├── README.md       # This file
└── LICENSE         # MIT
```

---

## 🎨 Customization

Edit `example.html` directly:

```css
/* Change theme colors (lines 15-16) */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

```js
// Change storage key (line 168)
const STORAGE_KEY = 'important-todo-list';
```

---

## 📄 License

MIT — free to use, modify, distribute.

---

## 🤝 Contributing

PRs welcome! Ideas:
- Dark mode toggle
- Drag-to-reorder
- Due dates / reminders
- Export / import JSON
- Keyboard shortcuts help overlay

---

**Made with ❤️ in a single file**