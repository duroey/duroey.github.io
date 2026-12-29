"""Build the bilingual personal site with Python's standard library."""

import html
import json
import os
from pathlib import Path


out = Path(__file__).resolve().parent / "docs"
root = os.environ.get("BASE_URL", "https://duroey.github.io").rstrip("/")
gh = "https://github.com/duroey"
email = "duroeyli@gmail.com"
dialogue = gh + "/agentsview/commit/ae7d3fabab9849d55f040e2712d868ee864425f4"
mytype = gh + "/MyType"
open_skydive = "https://github.com/Anil-matcha/open-skydive"
deskdive = "https://github.com/lymvista/DeskDive"
cpmo = "https://github.com/OpenBMB/CPM-o-Desktop"
tree = gh + "/dsh-study-tree"
pages = ("", "mytype/", "collaboration/", "dsh-study-tree/")
merged = "https://github.com/search?q=is%3Apr+is%3Amerged+author%3Aduroey+-user%3Aduroey&type=pullrequests"
esc = html.escape


def link(url, title):
    """Format a link while escaping both the destination and the label."""
    return f'<a href="{esc(url)}">{esc(title)}</a>'


def story_title(t):
    """Use the same title in the essay, writing index and link previews."""
    return t("From Typeless to MyType and full-duplex AI", "从 Typeless 到 MyType，再到全双工多模态")


def homepage(t, base):
    """Render the introduction, work, contributions and essays in one language."""
    writing = base + "collaboration/"
    story = base + "mytype/"
    intro = [
        t(
            "What bothered me about Typeless was the shortcut. It didn’t feel like a shortcut.",
            "我用 Typeless 的时候就发现，快捷键不快捷。",
        ),
        t(
            f"I’d already clicked into the text box. Why press a key before I could speak? I built {link(story, 'MyType')} on top of Type4Me so I could just start talking. Once I got rid of that keypress, I found out how much it had been doing for me.",
            f"我都点进输入框了，为什么还得按个键才能说话？我动手改了 Type4Me，做了 {link(story, 'MyType')}。等我真把这一下省掉，才发现它替我解决了一个挺难的问题。",
        ),
        t(
            "Imagine I’m pointing at some code and saying “Delete this line.” I could be explaining a change to the person next to me. I could be asking an AI to make the edit. Same face on camera, same voice, same words. How does the computer know when to act?",
            "我指着屏幕说“这行删掉”。可能是在给旁边的人讲代码，也可能是在让 AI 动手改。摄像头看到的是同一张脸，麦克风听到的是同一句话。电脑怎么知道哪一次该动手？",
        ),
        t(
            "That’s how I got interested in " + link(story, "full-duplex multimodal AI") + ". I want it to know when I’m talking to it, and to catch a change of plan even while it’s speaking or working.",
            "假如 AI 边说边改，我插一句“等等”，它听得见吗？还来得及停手吗？我起初只想少按一个键，后来却研究起了" + link(story, "全双工多模态交互") + "。",
        ),
    ]
    projects = [
        ("DSH Study Tree", tree, t(
            "I built a DeepSeek Harness plugin that forks a conversation from selected text. Each branch is a real session, with a way back to the exact passage in its parent. " + link(base + "dsh-study-tree/", "Walkthrough"),
            "我做的 DeepSeek Harness 插件。选中一句话追问，就会派生一条继承上下文的独立会话。问完还能跳回原文。" + link(base + "dsh-study-tree/", "看一个例子"))),
        (t("AI hardware ideas", "AI 硬件灵感生成器"), gh + "/ai-hardware-inspiration", t(
            "I built a Python tool that combines sensors, actuators and everyday objects, generates product ideas and looks for similar products. " + link(gh + "/ai-hardware-inspiration/blob/main/generator/generate.py", "Generator"),
            "我把传感器、执行器和日常用品编成目录，用 Python 抽取组合，让模型构思用途，再搜索有没有人做过类似的产品。" + link(gh + "/ai-hardware-inspiration/blob/main/generator/generate.py", "生成代码"))),
    ]
    trainer = "https://github.com/bghira/SimpleTuner"
    looped = "https://github.com/jasontitus/loopedqwen"
    handoff = link(trainer + "/pull/2850", t("a configuration bug", "远程训练读错配置的问题"))
    contributions = [
        ("Looped Qwen", looped, 9, t(
            "I added tensor parallelism to the vLLM backend, sharding LoRA adapters with the base weights. The full BF16 Qwen4-35B-A3B model ran on four RTX 4090s and passed all five generation checks.",
            "给 vLLM 后端加上张量并行，按底座权重的切分方式拆分 LoRA。用 4 张 RTX 4090 跑通完整的 BF16 版 Qwen4-35B-A3B，5 个生成测试全部通过。")),
        ("SimpleTuner", trainer, 2874, t(
            f"I fixed {handoff} that sent remote workers back to the default settings, verified a two-node SDXL LoRA run, then added single-GPU training jobs on Kubernetes through Kubeflow.",
            f"修复{handoff}，用两台机器下发并执行了一个 SDXL LoRA 训练任务。随后接入 Kubeflow，让 SimpleTuner 能在 Kubernetes 上启动单卡训练任务。")),
        ("Open Skydive", open_skydive, 765, t(
            "I added a way to share a covered Mac window with Live without bringing it to the front.",
            "让 Live 同时看到桌面和被遮住的 Mac 窗口，不打断前台操作。")),
        ("DeskDive", deskdive, 350, t(
            "I wrote instructions and tests to help the model separate “See you at four” from “Does that sound too abrupt?”",
            "改了实时模型的指令并补上测试，帮助它区分要写给朋友的“明天四点见”和问助手的“这样说合适吗？”")),
    ]
    project_rows = "".join(
        f'<div><dt>{link(url, name)}</dt><dd>{copy}</dd></div>'
        for name, url, copy in projects
    )
    fork = t(
        "In my " + link(dialogue, "agentsview fork") + " I added a dialogue-only archive for Claude Code and Codex. It keeps tool logs out of search results and includes tests for the parser, database and indexing path.",
        "我还在自己的 " + link(dialogue, "agentsview 分支") + "里给 Claude Code 和 Codex 加了纯对话归档，过滤工具日志，给解析、入库和索引都补了测试。",
    )

    evidence = {
        "Looped Qwen": (
            looped + "/pull/9/files",
            t("What changed on two GPUs?", "双卡推理省了多少显存？"),
            t("On L40S cards, I compared the same FP8 checkpoint at TP=1 and TP=2. All five greedy outputs matched token for token. Peak memory above baseline fell from 39.32 GiB on one card to 22.42 and 22.43 GiB per card. Batch-one throughput also fell, from 6.59 to 5.70 tokens/s. The four-card BF16 run used a different setup, with the 38.1 GiB embedding table in host memory.",
              "在 L40S 上，我用同一套 FP8 权重做单卡、双卡对照。5 条提示的贪心生成结果逐个 token 一致。单卡显存峰值增量是 39.32 GiB，双卡分别为 22.42 和 22.43 GiB。每次只发一条请求时，吞吐也从每秒 6.59 个 token 降到了 5.70 个。另一次 4 卡 4090 测试用的是 BF16 权重，38.1 GiB 的嵌入表放在主机内存里。"),
        ),
        "SimpleTuner": (
            trainer + "/pull/2850/files",
            t("How I checked the fix", "怎样确认远端真的在跑这份配置？"),
            t("The worker received the right settings, but the trainer silently loaded its defaults. I changed the handoff to use a job-specific JSON file and CONFIG_PATH. In a two-node test, the remote worker took one SDXL LoRA training step, wrote a checkpoint and produced weights with finite values in all 192 tensors.",
              "远程节点明明收到了配置，训练进程却读了默认文件。我改成每个任务单独写一份 JSON，再通过 CONFIG_PATH 指给训练进程。双机测试里，远端跑完一步 SDXL LoRA 训练，生成了检查点和最终权重。保存的 192 个张量里都没有无穷值或 NaN。"),
        ),
    }

    def contribution_note(name):
        """Show optional measurements next to the relevant upstream patch."""
        if name not in evidence:
            return ""
        url, label, note = evidence[name]
        code = link(url, t("View code changes", "查看代码改动"))
        return f'<details><summary>{esc(label)}</summary><p>{esc(note)} {code}</p></details>'

    pr_rows = "".join(
        f'<div><dt><a href="{repo}/pull/{number}">{name} <small>#{number}</small></a></dt><dd>{copy}{contribution_note(name)}</dd></div>'
        for name, repo, number, copy in contributions
    )
    qwen = link("https://github.com/QwenAudio/qwen-audio-agent/pull/676", "Qwen Audio Agent")
    cpm = link(cpmo + "/pull/17", "CPM-o-Desktop #17")
    scope = link(cpmo + "/pull/18", "#18")
    draft = link(open_skydive + "/pull/766", "Open Skydive #766")
    more = t(
        f"I’ve also proposed changes to {draft} for dictating a reply while asking for feedback, to {qwen} for resuming a conversation by voice, and to {cpm} and {scope} for steering or stopping a specific task.",
        f"另有几项提案，涉及边口述边问助手（{draft}）、用语音接着上次的会话聊（{qwen}），以及给指定任务追加指令或叫停（{cpm} 和 {scope}）。",
    )
    essay = t("Who should my personal agent introduce me to?", "个人智能体该介绍我认识谁？")
    return f"""
<div class="intro">
  {''.join('<p>' + p + '</p>' for p in intro)}
  <p class="contacts">{link(gh, 'GitHub')}{link('mailto:' + email, email)}</p>
</div>
<section id="contributions">
  <div class="heading">
    <h2>{t("Open source contributions", "开源贡献")}</h2>
    <a class="more" href="{esc(merged)}">{t("Merged PRs", "已合并的 PR")} <span aria-hidden="true">↗</span></a>
  </div>
  <dl>{pr_rows}</dl>
  <p class="proposals">{more}</p>
</section>
<section id="projects">
  <div class="heading">
    <h2>{t("My open source projects", "我的开源项目")}</h2>
    <a class="more" href="{gh}?tab=repositories">{t("Repositories", "代码仓库")} <span aria-hidden="true">↗</span></a>
  </div>
  <dl>{project_rows}</dl>
  <p class="proposals">{fork}</p>
</section>
<section id="writing">
  <h2>{t("Writing", "随笔")}</h2>
  <ul class="essays">
    <li>{link(story, story_title(t))}</li>
    <li>{link(writing, essay)}</li>
  </ul>
</section>
<section id="contact">
  <h2>{t("Write to me", "给我写信")}</h2>
  <p>{t("Is there something you could show me in ten seconds that would take ten minutes to explain in writing? I’d love to hear about it, especially if you’re trying to teach it to an AI.", "你手边有没有一件事，演示只要十秒，写清楚却得花十分钟？如果你也在琢磨怎么把它教给 AI，我很想听听你的例子。")}</p>
  <p>{link('mailto:' + email, email)}</p>
</section>"""


def build_language(zh):
    """Write one homepage and its three articles, with matching translations."""
    def t(en, cn):
        """Choose the local version of a label or paragraph."""
        return cn if zh else en

    lang = t("en", "zh-CN")
    base = t("/", "/zh/")
    alt = t("/zh/", "/")
    mtcode = mytype + t("/blob/main/README.en.md", "")
    titles = [
        t("duroey — Personal website, projects and writing", "duroey｜个人主页、作品与随笔"),
        story_title(t) + t(" | duroey", "｜duroey"),
        t("Who should my personal agent introduce me to? | duroey", "个人智能体该介绍我认识谁？｜duroey"),
        t("DSH Study Tree — Branch conversations in DeepSeek Harness | duroey", "DSH Study Tree｜在 DeepSeek Harness 里划词创建会话分支 · duroey"),
    ]
    descs = [
        t("I’m duroey. I built MyType after using Typeless. I work on full-duplex multimodal AI and contribute to Looped Qwen, SimpleTuner, Open Skydive and DeskDive.", "我是 duroey。我做了 Mac 语音输入法 MyType，正在研究全双工多模态。这里有我从用 Typeless 到做免按键听写的经历，以及我对 Looped Qwen、SimpleTuner、Open Skydive 和 DeskDive 的贡献。"),
        t("Using Typeless made me want to dictate without pressing a key. Building MyType left me with a harder question. How can an AI tell when I’m talking to it, even while it’s speaking?", "我用 Typeless 时发现快捷键不快捷。给 MyType 做完免按键听写，我开始琢磨一个更难的问题。AI 怎么知道我在跟它说话？它自己说话的时候，还能听出我改主意了吗？"),
        t("What would an AI need to ask before introducing two people who have been solving the same problem?", "两个人反复在解决同一个问题。个人智能体在介绍他们认识之前，还需要知道什么？"),
        t("How I follow a question in a new DeepSeek Harness session and return to the sentence where it started.", "如何在 DeepSeek Harness 里从一句话派生新对话，追问之后再回到原文。"),
    ]

    def page(ind, content):
        """Keep published URLs, social metadata and navigation in sync."""
        path = pages[ind]
        loc = root + base + path
        person = {
            "@type": "Person", "@id": root + "/#duroey", "name": "duroey",
            "url": root + "/", "sameAs": [gh], "email": "mailto:" + email,
            "image": root + "/assets/duroey.jpg",
            "knowsAbout": ["Personal AI agents", "Full-duplex multimodal interaction",
                           "Agent memory", "Human–AI collaboration", "macOS development"],
        }
        cover = root + "/assets/cover.png"
        schema = {
            "@context": "https://schema.org", "@type": "Article" if ind else "ProfilePage",
            "url": loc, "inLanguage": lang, "name": titles[ind], "description": descs[ind],
        }
        if ind:
            schema.update(author=person, headline=titles[ind], mainEntityOfPage=loc, image=cover)
        else:
            schema["mainEntity"] = person
        label = "div" if ind else "h1"
        identity = f'<img src="/assets/duroey.jpg" alt="" width="55" height="55">duroey'
        alternate = t("中文", "English")
        switch = f'<a class="language" href="{alt+path}" lang="{t("zh-CN", "en")}">{alternate}</a>'
        ht = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(titles[ind])}</title>
<meta name="description" content="{esc(descs[ind])}">
<meta name="author" content="duroey">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#fcfbf8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#191c1b" media="(prefers-color-scheme: dark)">
<link rel="canonical" href="{loc}">
<link rel="alternate" hreflang="en" href="{root}/{path}">
<link rel="alternate" hreflang="zh-CN" href="{root}/zh/{path}">
<link rel="alternate" hreflang="x-default" href="{root}/{path}">
<meta property="og:type" content="{'article' if ind else 'profile'}">
<meta property="og:url" content="{loc}">
<meta property="og:title" content="{esc(titles[ind])}">
<meta property="og:description" content="{esc(descs[ind])}">
<meta property="og:locale" content="{t('en_US','zh_CN')}">
<meta property="og:site_name" content="duroey">
<meta property="og:image" content="{cover}">
<meta property="og:image:alt" content="duroey · MyType · DSH Study Tree">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/jpeg" href="/assets/duroey.jpg">
<link rel="preload" href="/assets/source-serif-4.woff2" as="font" crossorigin>
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
<header class="masthead">
  <{label} class="identity" id="duroey"><a href="{base}">{identity}</a></{label}>
  <nav aria-label="{t("Main", "主要导航")}">
    {link(base + "#contributions", t("Contributions", "开源贡献"))}
    {link(base + "#projects", t("Projects", "项目"))}
    {link(base + "#writing", t("Writing", "随笔"))}
  </nav>
  {switch}
</header>
<main>{content}</main>
<footer{' id="contact"' if ind else ''}>
  {link(base, t("duroey · Home", "duroey · 首页"))}
  {link(gh, "GitHub")}
  {link("mailto:" + email, t("Email", "邮件"))}
  {switch}
</footer>
</body>
</html>
"""
        file = out / base.strip("/") / path / "index.html"
        file.parent.mkdir(exist_ok=True, parents=True)
        file.write_text(ht, encoding="utf-8")

    page(0, homepage(t, base))

    def art(ind, tag, title, items, refs):
        """Typeset an article and provide its sources and next links."""
        body = [f'<article><div class="eyebrow">{tag}</div><h1>{title}</h1>']
        for typ, txt in items:
            body.append(f'<p class="first">{txt}</p>' if typ == 'lead' else f'<{typ}>{txt}</{typ}>')
        refs_html = ''.join(link(url, lb) for url, lb in refs)
        body.append(f'<div class="refs">{refs_html}</div></article>')
        page(ind, "\n".join(body))

    launch = mytype + "/commit/d863516a3b7cbfe36adde0603716f317d1a4d399"
    wake = mytype + "/commit/a1b89cbcad515819bb2871e69b3c53d776f32585"
    focus = mytype + "/commit/10334fcd93d21872f92df1cc69c912cbe0e03d6b"
    upstream = link("https://github.com/joewongjc/type4me", "Type4Me")
    art(1, t("Personal notes · MyType", "随笔 · MyType"), story_title(t), [
        ("lead", t(
            "What bothered me about Typeless was the shortcut. It didn’t feel like a shortcut.",
            "我用 Typeless 的时候就发现，快捷键不快捷。")),
        ("p", t(
            "I’ve just clicked into a text box. The cursor is blinking right there. Why do I still have to reach for the keyboard before I can say anything?",
            "我都已经点进输入框了，光标就在那儿一闪一闪的。为什么还要再按一下键，我才可以说话？")),
        ("p", t(
            f"I built {link(mtcode, 'MyType')} on top of {upstream}, an open-source Mac dictation app. My first attempt at {link(wake, 'hands-free dictation')} was simple. If the cursor was in a text field and the mic picked up enough sound, start recording. I could speak, pause to think and carry on, all without touching the keyboard.",
            f"我就在开源的 {upstream} 上动手改，做了 {link(mtcode, 'MyType')}。最早那版{link(wake, '免按键听写')}很简单。只要光标在输入框里，麦克风收到的声音够大，就开始录。我说一句，停下来想一想，接着说，手不用再去碰键盘。")),
        ("h2", t("Who am I talking to?", "我在跟谁说话？")),
        ("p", t(
            "Someone sitting next to me can be loud enough to set it off, too. So I got the camera involved. I tried tracking mouth movements. MyType’s focus mode now " + link(focus, "lines up the mic and camera over the same 960 milliseconds") + " to check the sound level, whether I’m in the frame and which way I’m facing.",
            "旁边的人一说话，声音也够大。怎么办？我给输入法接上了摄像头，试过看嘴有没有动。现在的聚焦听写会把" + link(focus, "同一段 960 毫秒里的声音和画面对齐") + "，看音量够不够、镜头里是不是我、我有没有朝着屏幕。")),
        ("p", t(
            "Here’s the case that still bothers me. I’m showing someone a bug. I’m looking straight at the screen, pointing at a line of code, explaining what’s wrong. The camera has the right face. It’s my voice. I’m even looking in the right direction. And I don’t want a single word of that explanation typed into the editor.",
            "有个情况一直让我觉得特别麻烦。我盯着屏幕，指着一行代码给旁边的人讲，这里为什么有问题。人是我，话是我说的，眼睛也看着屏幕。每一项都对，可这段话一个字都不该打进去。")),
        ("p", t(
            "Only then did I appreciate what I’d given up with the shortcut. Every time I pressed it, I was telling the computer who I was talking to.",
            "以前按一下键，我顺手就把“这句是对你说的”这件事交代清楚了。现在省了这一下，我得想办法让电脑自己听出来。")),
        ("blockquote", t(
            "“See you at three. Sorry, four. Does that sound too abrupt?”",
            "“明天三点，不对，四点见。这样说会不会太生硬？”")),
        ("p", t(
            "This is a test case I used in " + link(deskdive + "/pull/350", "DeskDive") + ". I haven’t even paused and I’ve already switched audiences. My friend should get “See you at four.” I want the assistant to answer the question. I changed the live model’s instructions and added tests. I also " + link(open_skydive + "/pull/766", "proposed a check in Open Skydive") + " so the Mac would verify the original field and selection before inserting a draft.",
            "这是我给 " + link(deskdive + "/pull/350", "DeskDive") + " 改模型指令、补测试时用的例子。光标没动，话没停，说话的对象已经换了。写给朋友的是“明天四点见”，后半句是问 AI 的。我还给 " + link(open_skydive + "/pull/766", "Open Skydive 提了个改动") + "，让 Mac 落笔前再确认一遍，输入框和选区都还在原处。")),
        ("h2", t("Which agent should hear me?", "跟 AI 说，也得分清跟哪个 AI 说")),
        ("p", t(
            "I often have Codex, Claude Code and Antigravity open at once. I remember what I asked them to do. I don’t necessarily remember which conversation I said it in. If I have to open every window and read through the history, I’ve got a bigger interruption on my hands than pressing a key.",
            "我同时开着 Codex、Claude Code 和 Antigravity。昨天交代过的事我记得，在哪个窗口、哪条会话里说的，我未必记得。要是每次开口之前都得挨个翻一遍，光找窗口就比按快捷键费事多了。")),
        ("p", t(
            "The same evening I added hands-free dictation, I also made it possible to " + link(launch, "open a project by saying its name") + ". Since then I’ve built local search across sessions, a way to hand a task from one agent to another, and a shared inbox. When one of them needs me, I can go straight back to the original window and see the exact command or code change.",
            "我加自动听写的那个晚上，还写了另一个功能，" + link(launch, "报出项目名就能启动 Claude Code") + "。后来我做了跨会话的本地检索、任务交接和共用的收件箱。一个 Agent 查完原因，可以把来龙去脉交给另一个接着改。轮到我确认时，点回原窗口，就能看到它跑了哪条命令、改了哪几行。")),
        ("p", t(
            "There’s still a separate agent shortcut in MyType. Yes, I put a shortcut in the app I built to get rid of one. Until I can reliably distinguish a request to act from words I’m dictating, I want that choice in my hands.",
            "说来有点绕。我嫌快捷键不快捷，做了个输入法，里面至今还专门留着一个 Agent 快捷键。因为同一句“把这个删了”，我可能在口述一段对话，也可能真要它动手删。现在，这个区别我还得亲手告诉它。")),
        ("h2", t("What if it’s already doing the work?", "它已经动手了呢？")),
        ("p", t(
            "Suppose I’m talking an agent through a change. I point to a window and say “This one.” By the time the transcript is ready, I’ve switched windows. The frame the model needs is the one from the moment I spoke. And sometimes it needs a view that’s no longer on the desktop. In " + link(open_skydive + "/pull/765", "Open Skydive") + " I added a way to keep sharing a selected Mac window even when my editor is covering it.",
            "比如我一边操作一边讲“这个窗口留着”。等这几句话转成文字，我的鼠标早就移开了，窗口可能也被挡住了。要弄清楚“这个”指什么，AI 得看到我开口那一刻的画面。为了让它也能一直看到被挡住的窗口，我给 " + link(open_skydive + "/pull/765", "Open Skydive") + " 加了桌面和指定窗口同时共享的功能。")),
        ("p", t(
            "Timing matters in the other direction too. If I hear the AI start to explain the wrong change, I want to cut in immediately. Can it keep listening while it talks? Can what I just said change the action it’s about to take? That’s what led me to full-duplex multimodal interaction.",
            "反过来也一样。AI 刚说半句，我就听出来它理解错了。这时我插一句“等等”，它说话的同时能不能听见我？就算听见了，已经准备执行的动作还改得过来吗？这两个问题把我带到了全双工多模态。")),
        ("p", t(
            "I’ve been experimenting with MiniCPM-o duplex calls in MyType. I also sent two patches to CPM-o-Desktop. " + link(cpmo + "/pull/17", "The first") + " forwards a correction like “Only change the tests” to the running Codex or Claude Code session. The agent still decides when to act on it.",
            "我在 MyType 里用 MiniCPM-o 做了双工通话实验，也给 CPM-o-Desktop 提交了两份改动。" + link(cpmo + "/pull/17", "第一份") + "是让“只改测试”这类补充指令能送进正在运行的 Codex 或 Claude Code 会话。至于什么时候执行，还得看接收指令的 Agent。")),
        ("p", t(
            link(cpmo + "/pull/18", "The second") + " came out of a bug in a two-task test. With a flight search and a weather check running, “成都的机票不用查了” (“Stop looking for flights to Chengdu”) stopped both. A rule had read the last character of Chengdu, 都, as “all.” My patch keeps the selected task IDs and checks them against the tasks that existed when the request came in. I tested that part with simulated sessions.",
            link(cpmo + "/pull/18", "第二份") + "改的是个很具体的 bug。测试里，一个任务在查机票，一个在查天气。输入“成都的机票不用查了”，两个任务居然都停了。原来规则把“成都”的“都”认成了“全部”。我改了判断逻辑，把这句话进来时选中的任务编号一直传到执行那一步，用模拟会话做了回归测试。")),
        ("p", t(
            "I still want to show an AI a workflow once and get back instructions someone else can follow. But I keep coming back to that shortcut. Before, one keypress told the computer when to listen and which window to write in. Now I’m trying to make sure it hears a correction in time and changes only the thing I meant.",
            "我还想有一天，边操作边讲一遍，就能把这次演示整理成别人照着能做的操作指南。可每次做到这种细节，我又想起最初那个快捷键。按下去的那一刻，什么时候听、往哪个窗口写，都定了。现在我想把手腾出来，这些事就得让电脑自己弄明白。")),
    ], [
        (mtcode, t("MyType on GitHub", "MyType 源码")),
        (mytype + "/blob/main/LICENSE", t("MyType license", "MyType 许可")),
        (mytype + "/releases", t("Mac releases", "Mac 版本下载")),
        (base + "#contributions", t("Open source contributions", "我的开源贡献")),
    ])
    art(2,t('Research note','研究笔记'),t('Who should my personal agent introduce me to?','个人智能体该介绍我认识谁？'),[
    ('lead',t('I want an introduction to tell me something I could not learn by reading two résumés side by side. What could we actually start together?','我期待一次介绍能回答一个翻完两份简历也很难判断的问题。我们两个人，眼下能一起做成什么？')),
    ('h2',t('The same work can point in opposite directions','相同的经历，可能指向相反的意愿')),
    ('p',t('Imagine two people whose recent projects both involve correcting subtitles. One is building a better editor. The other spends Friday nights fixing captions by hand and wants to stop. Calling both of them “subtitle experts” loses the reason they might want to meet.','举个假设的例子。两个人最近都在反复修改字幕。一个人在做更好用的编辑器，另一个人每周五晚上都要手工校对，很想把时间省下来。只给两个人都贴上“字幕专家”的标签，就漏掉了他们值得认识的原因。')),
    ('p',t('A third person might have exactly the same work history and no desire to talk about subtitles again. Before proposing an introduction, the agent needs a small piece of information that the work itself cannot supply.','还有一种可能。第三个人留下几乎相同的工作记录，却再也不想聊字幕了。光看工作记录，智能体还缺一条关键信息。')),
    ('blockquote',t('“If someone had a prototype, would you want to try it on your next edit?”','“如果有人做出了原型，你愿意在下一次剪片时试一下吗？”')),
    ('p',t('The answer changes what the agent should do. Even a clear yes applies to a trial, with its own limits. It leaves open whether this person wants to advise a team, share footage, or take on a longer project.','这个问题的答案会改变下一步行动。就算对方说愿意，也只说明愿意试用。是否愿意分享素材、长期参与、加入一个团队，还要分别确认。')),
    ('h2',t('What the conversation can tell me','对话能留下什么')),
    ('p',t('In my '+link(dialogue, 'agentsview fork')+', I added an option to keep just the human and assistant dialogue in Claude Code and Codex archives. A line like “I have to fix this every Friday” can be easier to find without pages of tool output. It still takes a question to learn whether the person wants help.','我在自己的 '+link(dialogue, 'agentsview 分支')+'里给 Claude Code 和 Codex 加了一种只保留对话正文的归档方式。过滤掉工具日志，更容易找到“这件事我每周五都得重做”这样的原话。至于对方愿不愿意找人一起解决，得再问一句。')),
    ('h2',t('A test for the introduction','怎样检验一次介绍')),
    ('p',t('I would keep the work histories fixed and vary one fact at a time. Is the editor open to a trial? Is the builder looking for a tester or a cofounder? Did both agree to share the relevant details? Compare the decisions to ask a question, propose a meeting or stay quiet.','我想固定工作经历，每次只改一个条件。剪辑师现在是否愿意试用？开发者想找的是试用者还是合伙人？双方是否同意分享必要的信息？再比较智能体会选择追问、建议见面，还是暂时保持安静。')),
    ('p',t('I would keep raw conversations local and let each person approve the summary that leaves their device. After an introduction, I would ask each person whether they chose to take a concrete next step together. This is an experiment I’d like to run.','我希望原始会话留在本地，每个人都能亲自确认可以分享的摘要。介绍之后，我想分别问双方，是否自愿一起推进了下一件具体的事。这是我想做的一项实验。'))],
    [(dialogue,t('Dialogue archive code','对话归档代码')),(base+'mytype/','MyType')])
    art(3,t('Project notes','项目笔记'),t('DSH Study Tree, a way back to the original question','DSH Study Tree，追问之后怎么回来？'),[
    ('lead',t('I ask how a microphone captures sound. Two paragraphs in, I have a new question. If a recording is sampled at 48 kHz, does that say anything about the pitch of the sound?','我本来在问麦克风怎么采集声音。读到第二段，突然又想知道，录音的采样率是 48 kHz，这和我听到的声音有多高是什么关系？')),
    ('p',t('This is why I built dsh-study-tree, an independent community plugin for DeepSeek Harness. I want to chase that question for as long as it takes, then return to the explanation of the microphone.','我写了一个独立的 DeepSeek Harness 社区插件 dsh-study-tree。我想在这里停下来，把采样率问明白，再回到刚才读到的那一句。')),
    ('h2',t('Start from a passage','从回答里选一句话')),
    ('p',t('I select “sampling” in a completed answer and ask a question in a new branch. DeepSeek Harness creates a session with the conversation up to that turn. I can keep talking there without adding every detour to the original discussion.','我在一条已经回答完的消息里选中“采样”，用新问题创建分支。子会话继承截至这一轮的上下文。我能接着问下去，原来讲麦克风的对话保留在原处。')),
    ('blockquote',t('“If I record a 1 kHz tone at 48 kHz, how many samples are there in one cycle?”','“如果录的是 1 kHz 的纯音，采样率是 48 kHz，一个周期里有几个采样点？”')),
    ('p',t('There are 48 samples per cycle. The tone repeats 1,000 times each second, while the recorder takes 48,000 samples. I can branch again here to explore what happens when I change the pitch.','每个周期有 48 个采样点。一秒钟里，纯音振动 1,000 次，录音设备采样 48,000 次。从这里还能再分出去，看看改变音高会怎样。')),
    ('h2',t('Return to the microphone','回到麦克风')),
    ('p',t('I pick the parent session in the tree. The return control tries to locate the passage I selected. If I have another question about sampling tomorrow, I can reopen that branch as a normal chat.','我在树里选回父会话，点“回到原文”，插件会尝试定位当时选中的段落。明天想继续问采样率，刚才那条分支还是一个可以直接接着聊的会话。')),
    ('p',t('With '+link(base+'mytype/','MyType')+', I can describe a task to find a conversation again. Here I already know the exact passage I want to come back to, so I can mark it while I read.','我用 '+link(base+'mytype/','MyType')+' 时，可以说出一件事，再去找当时的会话。读到一个想要追问的词时，我已经知道以后想回到哪里，顺手把这个位置留下来就够了。'))],
    [(tree+t('/blob/main/README.en.md',''),t('Code and installation','代码与安装')),(tree+'/blob/main/ARCHITECTURE.md',t('Architecture','架构说明')),(tree+'/releases',t('Releases','版本下载'))])


def main():
    """Regenerate pages and crawler entry points without touching host proofs."""
    for zh in (False, True):
        build_language(zh)
    locs = [root + pre + suffix for pre in ("/", "/zh/") for suffix in pages]
    (out / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'  <url><loc>{esc(s)}</loc></url>\n' for s in locs)
        + '</urlset>\n', encoding="utf-8")
    (out / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {root}/sitemap.xml\n", encoding="utf-8")
    (out / "404.html").write_text("""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><link rel="stylesheet" href="/assets/style.css">
<title>Page not found · duroey</title></head>
<body><main><article><h1>Page not found</h1>
<p><a href="/">duroey · Home</a> &nbsp; <a href="/zh/" lang="zh-CN">中文主页</a></p>
</article></main></body></html>
""", encoding="utf-8")


if __name__ == "__main__":
    main()
