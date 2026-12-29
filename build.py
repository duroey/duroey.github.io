"""Build the bilingual personal site with Python's standard library."""

import html
import json
import os
from pathlib import Path


out = Path(__file__).resolve().parent / "docs"
root = os.environ.get("BASE_URL", "https://duroey.github.io").rstrip("/")
gh = "https://github.com/duroey"
email = "duroeyli@gmail.com"
work = gh + "/duroey/blob/main/"
brain = work + "projects/second-brain.md"
mytype = gh + "/MyType"
tree = gh + "/dsh-study-tree"
pages = ("", "mytype/", "collaboration/", "dsh-study-tree/")
merged = "https://github.com/search?q=is%3Apr+is%3Amerged+author%3Aduroey+-user%3Aduroey&type=pullrequests"
esc = html.escape


def link(url, title):
    """Format a link while escaping both the destination and the label."""
    return f'<a href="{esc(url)}">{esc(title)}</a>'


def homepage(t, base, thesis):
    """Render the introduction, work, contributions and essays in one language."""
    writing = base + "collaboration/"
    mytype_note = link(base + "mytype/", "MyType")
    intro = [
        t(
            f"I often figure out what I mean halfway through saying it. When I type, I can spend so long editing the first sentence that I forget the second. That’s why I started working on {mytype_note}, the dictation tool I use every day on my Mac.",
            f"我常常是说到一半，才想明白自己到底想说什么。可一打字，我就忍不住回头改第一句。等改满意了，第二句也忘了。为了能先一口气说完，我做了 {mytype_note}，一个我每天都在用的 Mac 语音输入工具。",
        ),
        t(
            "Lately I’ve been exploring full-duplex voice and video. Say I’m showing an AI how to check a spreadsheet. I point to a column, then say “Wait, the one to its right.” Can it follow that correction as it works? I’d like to walk it through a task once and get back instructions someone else can follow.",
            "最近我在研究全双工多模态交互。比如我一边指着屏幕，一边教 AI 核对两张表。它刚开始算，我改口说“等等，换右边那列”，它能跟上吗？我希望将来只要边做边讲一遍，AI 就能把这次演示整理成别人也能照着做的操作指南。",
        ),
        t(
            'I’m also curious about ' + link(writing, "who an AI might introduce me to") + ". If I’ve spent a week stuck on a problem, I’d love to meet someone who solved it and could use my help with the next step.",
            "我还在想，假如 AI 知道我这周一直卡在哪儿，能不能" + link(writing, "帮我认识一个人") + "？对方刚好解决了这个问题，而我也恰好能帮上对方的忙。",
        ),
    ]
    projects = [
        ("MyType", base + "mytype/", t(
            "I can describe yesterday’s task out loud and jump back to the original Codex or Claude Code window.",
            "说出昨天做的事，回到当时的 Codex 或 Claude Code 窗口接着做。")),
        ("DSH Study Tree", base + "dsh-study-tree/", t(
            "A DeepSeek Harness plugin for following a tangent and returning to the sentence that sparked it.",
            "在 DeepSeek Harness 里划词追问，再回到原来那句话。")),
        ("Second Brain", brain, t(
            "A private prototype that connects problems across my projects and takes me back to the conversations behind each link.",
            "从不同项目的对话里找线索，保留原文供我核实。代码暂未公开。")),
        (t("Desk companion", "桌面伴侣"), thesis, t(
            "An ESP32-S3 prototype with a camera, microphone and touchscreen of its own, connected to MyType.",
            "我用 ESP32-S3 做了台桌面原型，给 MyType 接上独立的摄像头、麦克风和触摸屏。")),
    ]
    contributions = [
        ("Open Skydive", "Anil-matcha/open-skydive", 765, t(
            "I added a way to share a covered Mac window with Live without bringing it to the front.",
            "让 Live 同时看到桌面和被遮住的 Mac 窗口，不打断前台操作。")),
        ("DeskDive", "lymvista/DeskDive", 350, t(
            "I wrote instructions and tests to help the model separate “See you at four” from “Does that sound too abrupt?”",
            "改进实时模型的指令并补上测试，帮助它区分要写下的“明天四点见”和问助手的“这样说合适吗？”")),
        ("Looped Qwen", "jasontitus/loopedqwen", 9, t(
            "I added tensor parallelism to the project’s vLLM backend and ran Looped Qwen4-35B across four RTX 4090s.",
            "给项目的 vLLM 后端加上张量并行支持，在四张 RTX 4090 上跑通了 Looped Qwen4-35B。")),
    ]
    project_rows = "".join(
        f'<div><dt>{link(url, name)}</dt><dd>{copy}</dd></div>'
        for name, url, copy in projects
    )
    pr_rows = "".join(
        f'<div><dt><a href="https://github.com/{repo}/pull/{number}">{name} <small>#{number}</small></a></dt><dd>{copy}</dd></div>'
        for name, repo, number, copy in contributions
    )
    qwen = link("https://github.com/QwenAudio/qwen-audio-agent/pull/676", "Qwen Audio Agent")
    cpm = link("https://github.com/OpenBMB/CPM-o-Desktop/pull/17", "CPM-o-Desktop")
    more = t(
        f"I’ve also proposed a way to follow up on existing sessions by voice in {qwen} and to steer a running coding task in {cpm}.",
        f"另外两项提案也和我平时用 AI 写代码有关。我想在 {qwen} 里用语音接着上次的会话聊，在 {cpm} 里随时给正在执行的编程任务追加指令。",
    )
    essay = t("Who should my personal agent introduce me to?", "个人智能体该介绍我认识谁？")
    longer = t("How I got from voice input to thinking about collaboration", "从语音输入到自发协作，我为什么把这些事放在一起")
    return f"""
<div class="intro">
  {''.join('<p>' + p + '</p>' for p in intro)}
  <p class="contacts">{link(gh, 'GitHub')}{link('mailto:' + email, email)}</p>
</div>
<section id="projects">
  <div class="heading">
    <h2>{t("Things I’ve made", "我做的东西")}</h2>
    <a class="more" href="{gh}?tab=repositories">{t("Repositories", "代码仓库")} <span aria-hidden="true">↗</span></a>
  </div>
  <dl>{project_rows}</dl>
</section>
<section id="contributions">
  <div class="heading">
    <h2>{t("Open source contributions", "开源贡献")}</h2>
    <a class="more" href="{esc(merged)}">{t("Merged PRs", "已合并的 PR")} <span aria-hidden="true">↗</span></a>
  </div>
  <dl>{pr_rows}</dl>
  <p class="proposals">{more}</p>
</section>
<section id="writing">
  <h2>{t("Writing", "随笔")}</h2>
  <ul class="essays">
    <li>{link(writing, essay)}</li>
    <li>{link(thesis, longer)}</li>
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
    thesis = work + t("THESIS.md", "THESIS.zh.md")
    mtcode = mytype + t("/blob/main/README.en.md", "")
    titles = [
        t("duroey — Personal website, projects and writing", "duroey｜个人主页、作品与随笔"),
        t("MyType — Finding my way back to Codex and Claude Code by voice | duroey", "MyType｜在 Mac 上用语音找回 Codex 和 Claude Code 会话 · duroey"),
        t("Who should my personal agent introduce me to? | duroey", "个人智能体该介绍我认识谁？｜duroey"),
        t("DSH Study Tree — Branch conversations in DeepSeek Harness | duroey", "DSH Study Tree｜在 DeepSeek Harness 里划词创建会话分支 · duroey"),
    ]
    descs = [
        t("I’m duroey. I make MyType and DSH Study Tree and explore full-duplex multimodal interaction. My projects, writing and contributions to Open Skydive, DeskDive and Looped Qwen.", "我是 duroey，做了 MyType 和 DSH Study Tree，正在研究全双工多模态交互。这里有我的项目、随笔，以及给 Open Skydive、DeskDive 和 Looped Qwen 提交的代码。"),
        t("Why I built a Mac dictation tool that can find my original Codex, Claude Code or Antigravity session and let me pick up where I left off.", "我为什么把 Mac 语音输入法做成了能找回 Codex、Claude Code 或 Antigravity 会话的工具。"),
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
    {link(base + "#projects", t("Projects", "项目"))}
    {link(base + "#contributions", t("Contributions", "开源贡献"))}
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

    page(0, homepage(t, base, thesis))

    def art(ind, tag, title, items, refs):
        """Typeset an article and provide its sources and next links."""
        body = [f'<article><div class="eyebrow">{tag}</div><h1>{title}</h1>']
        for typ, txt in items:
            body.append(f'<p class="first">{txt}</p>' if typ == 'lead' else f'<{typ}>{txt}</{typ}>')
        refs_html = ''.join(link(url, lb) for url, lb in refs)
        body.append(f'<div class="refs">{refs_html}</div></article>')
        page(ind, "\n".join(body))

    art(1,t('Project notes','项目笔记'),t('MyType, from dictation to a voice workspace','MyType，从输入法到语音工作台'),[
    ('lead',t('I started with a small problem. If I edit the first sentence while I’m still thinking, I lose the second one. I wanted to speak into the app I was already using.','有时第一句话还没打完，我已经开始改它。等改满意，第二句话却忘了。我希望在手边的编辑器里开口，先把这一段想法完整说出来。')),
    ('p',t('I built MyType on macOS, starting from '+link('https://github.com/joewongjc/type4me','Type4Me')+'. It supports local and cloud speech recognition. I can keep the transcript as spoken or choose to have it edited or translated.','我基于 '+link('https://github.com/joewongjc/type4me','Type4Me')+' 开发了 macOS 上的 MyType。它支持本地和云端语音识别。说完后，我可以保留原话，也可以让它润色或翻译。')),
    ('h2',t('One sentence, two intentions','同一句话，两种意图')),
    ('blockquote',t('“Find the task from yesterday where the window looked idle but the command was still running.”','“帮我找一下昨天那个窗口看着没动、命令还在后台跑的任务。”')),
    ('p',t('When I’m drafting this page, those words belong on the page. When I’m debugging, I want the exact window back. I kept separate shortcuts for dictation and agent requests. For a request, I can review matching sessions, open the original conversation and check the work myself.','写下这句话时，我需要它原样出现在文章里。真在排查故障时，我想要的是昨天的窗口。所以我保留了两条快捷路径。听写把原话落到光标处，Agent 请求则检索候选会话，让我选中原始现场，回去核查。')),
    ('h2',t('How I find a Codex or Claude Code session on my Mac','在 Mac 上找回 Codex 或 Claude Code 会话')),
    ('p',t('I work across Codex, Claude Code and Antigravity. A shared inbox lets me see which tasks are waiting for me and which are still running. I can hand off context to another agent and return to inspect a command or a diff.','我会来回使用 Codex、Claude Code 和 Antigravity。共享收件箱把等待确认、仍在运行的工作放在一起。我可以交接上下文，也可以回到原会话看它到底执行了哪条命令、改了哪一行代码。')),
    ('h2',t('When speech alone is ambiguous','说话声还不够')),
    ('p',t('If somebody else is talking while I demonstrate something, volume is a poor guide to whose words belong in the editor. MyType’s focus mode combines face and mouth movement with sound. I’m also experimenting with full-duplex conversation using MiniCPM-o.','我正在操作演示时，旁边也有人说话。只看音量，很难决定哪句话该进入编辑器。MyType 的聚焦听写结合了人脸、嘴部运动和声音。我也在用 MiniCPM-o 实验全双工通话。')),
    ('h2',t('What I want to try next','接下来想做的实验')),
    ('p',t('I want to compare two tables on screen, point to a column, then interrupt myself and pick another. A personal agent should follow the correction while it works, and let me inspect the revised action. Eventually I want to demonstrate a workflow once and turn it into a procedure another person can follow. Connecting live video, corrections and procedure generation is still research.','我想一边演示怎么核对两张表，一边指出要比较的列，选错时随时开口更正。智能体应该在执行中听到改口，及时调整动作，还允许我检查。最终，我希望边操作边讲，一键生成别人能照着执行的 SOP。把实时画面、纠正和流程生成连起来，仍是研究目标。'))],
    [(mtcode,t('MyType on GitHub','GitHub 仓库')),(mytype+'/releases',t('Mac releases','Mac 版本下载')),(base+'collaboration/',t('From memory to collaboration','从记忆到协作'))])
    art(2,t('Research note','研究笔记'),t('Who should my personal agent introduce me to?','个人智能体该介绍我认识谁？'),[
    ('lead',t('I want an introduction to tell me something I could not learn by reading two résumés side by side. What could we actually start together?','我期待一次介绍能回答一个翻完两份简历也很难判断的问题。我们两个人，眼下能一起做成什么？')),
    ('h2',t('The same work can point in opposite directions','相同的经历，可能指向相反的意愿')),
    ('p',t('Imagine two people whose recent projects both involve correcting subtitles. One is building a better editor. The other spends Friday nights fixing captions by hand and wants to stop. Calling both of them “subtitle experts” loses the reason they might want to meet.','举个假设的例子。两个人最近都在反复修改字幕。一个人在做更好用的编辑器，另一个人每周五晚上都要手工校对，很想把时间省下来。只给两个人都贴上“字幕专家”的标签，就漏掉了他们值得认识的原因。')),
    ('p',t('A third person might have exactly the same work history and no desire to talk about subtitles again. Before proposing an introduction, the agent needs a small piece of information that the work itself cannot supply.','还有一种可能。第三个人留下几乎相同的工作记录，却再也不想聊字幕了。光看工作记录，智能体还缺一条关键信息。')),
    ('blockquote',t('“If someone had a prototype, would you want to try it on your next edit?”','“如果有人做出了原型，你愿意在下一次剪片时试一下吗？”')),
    ('p',t('The answer changes what the agent should do. Even a clear yes applies to a trial, with its own limits. It leaves open whether this person wants to advise a team, share footage, or take on a longer project.','这个问题的答案会改变下一步行动。就算对方说愿意，也只说明愿意试用。是否愿意分享素材、长期参与、加入一个团队，还要分别确认。')),
    ('h2',t('Where a personal memory helps','个人记忆能做什么')),
    ('p',t('I built '+link(brain,'Second Brain')+', a private Python and SQLite prototype for my own Codex and Claude histories. It extracts problems, attempted solutions and corrections with references to the original conversations. I test a proposed link between projects by removing each source in turn. If the same idea survives without one of them, that source may have added very little.','我做了一个私有的 Python 和 SQLite 原型 '+link(brain,'Second Brain')+'，把自己的 Codex 和 Claude 会话整理成问题、尝试和纠错，每项都保留原文依据。发现一条跨项目的联系时，我会分别拿掉一侧来源再试。如果去掉某一侧仍能得到同样的主张，它可能没提供多少新信息。')),
    ('h2',t('A test for the introduction','怎样检验一次介绍')),
    ('p',t('I would keep the work histories fixed and vary one fact at a time. Is the editor open to a trial? Is the builder looking for a tester or a cofounder? Did both agree to share the relevant details? Compare the decisions to ask a question, propose a meeting or stay quiet.','我想固定工作经历，每次只改一个条件。剪辑师现在是否愿意试用？开发者想找的是试用者还是合伙人？双方是否同意分享必要的信息？再比较智能体会选择追问、建议见面，还是暂时保持安静。')),
    ('p',t('I would keep raw conversations local and let each person approve the summary that leaves their device. After an introduction, I would ask each person whether they chose to take a concrete next step together. This is a proposed experiment. My current prototype works across my own projects.','我希望原始会话留在本地，每个人都能亲自确认可以分享的摘要。介绍之后，我想分别问双方，是否自愿一起推进了下一件具体的事。跨人协作仍是实验设想，目前的原型处理的是我自己的不同项目。'))],
    [(brain,t('Second Brain design','Second Brain 设计')),(thesis,t('My four-layer thesis','四层构想')),(base+'mytype/','MyType')])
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
