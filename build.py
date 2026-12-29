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
open_skydive = "https://github.com/Anil-matcha/open-skydive"
deskdive = "https://github.com/lymvista/DeskDive"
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


def homepage(t, base, thesis):
    """Render the introduction, work, contributions and essays in one language."""
    writing = base + "collaboration/"
    story = base + "mytype/"
    intro = [
        t(
            "Typeless got me into voice dictation. When I type, I can spend so long editing the first sentence that I forget the second. When I talk, I can get to the third sentence before I work out how the first one should go.",
            "用上 Typeless 后，我习惯了对着电脑说话。打字时，第一句改来改去，第二句就忘了。说话时，我可以讲到第三句，才想明白第一句该怎么写。",
        ),
        t(
            f"When I’m coding with AI, though, I can dictate “Open yesterday’s project” perfectly and still have to go looking for it. So I started adapting an open-source Mac dictation app, Type4Me. With my version, {link(story, 'MyType')}, I can describe what I was doing and jump back into the conversation.",
            f"可我跟 AI 一起写代码时，说一句“打开昨天那个项目”，输入法就算一个字都没打错，项目还得我自己找。于是我动手改了 Mac 上的开源语音输入法 Type4Me，做成了 {link(story, 'MyType')}。现在我说说昨天在忙什么，就能找回当时的对话。",
        ),
        t(
            "Once I’m back in that window, I want to be able to cut in as the AI talks me through an edit. “Wait, change this line.” To understand “this line” it has to see where I’m pointing. To catch “wait” it has to listen while it talks. That’s how I got interested in " + link(story, "full-duplex multimodal AI") + ".",
            "回到那个窗口，AI 正讲着它打算怎么改，我想插一句“等一下，改这行”。要听懂“这行”，它得看见我的光标指在哪儿。要听见“等一下”，它自己说话的时候也得听我说。怎么让 AI 跟得上这句插话，就是我现在研究" + link(story, "全双工多模态交互") + "的起点。",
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
        ("Open Skydive", open_skydive, 765, t(
            "I added a way to share a covered Mac window with Live without bringing it to the front.",
            "让 Live 同时看到桌面和被遮住的 Mac 窗口，不打断前台操作。")),
        ("DeskDive", deskdive, 350, t(
            "I wrote instructions and tests to help the model separate “See you at four” from “Does that sound too abrupt?”",
            "改进实时模型的指令并补上测试，帮助它区分要写下的“明天四点见”和问助手的“这样说合适吗？”")),
        ("Looped Qwen", "https://github.com/jasontitus/loopedqwen", 9, t(
            "I added tensor parallelism to the project’s vLLM backend and ran Looped Qwen4-35B across four RTX 4090s.",
            "给项目的 vLLM 后端加上张量并行支持，在四张 RTX 4090 上跑通了 Looped Qwen4-35B。")),
    ]
    project_rows = "".join(
        f'<div><dt>{link(url, name)}</dt><dd>{copy}</dd></div>'
        for name, url, copy in projects
    )
    pr_rows = "".join(
        f'<div><dt><a href="{repo}/pull/{number}">{name} <small>#{number}</small></a></dt><dd>{copy}</dd></div>'
        for name, repo, number, copy in contributions
    )
    qwen = link("https://github.com/QwenAudio/qwen-audio-agent/pull/676", "Qwen Audio Agent")
    cpm = link("https://github.com/OpenBMB/CPM-o-Desktop/pull/17", "CPM-o-Desktop")
    draft = link(open_skydive + "/pull/766", "Open Skydive #766")
    more = t(
        f"I’ve also proposed letting people dictate a reply and ask for feedback in one breath in {draft}, pick up a conversation by voice in {qwen}, and steer a coding task as it runs in {cpm}.",
        f"我还提交了三项提案。我想在 {draft} 里边口述边问 AI 怎么改，在 {qwen} 里用语音接着上次的会话聊，在 {cpm} 里随时给正在执行的编程任务追加指令。",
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
    <li>{link(story, story_title(t))}</li>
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
        story_title(t) + t(" | duroey", "｜duroey"),
        t("Who should my personal agent introduce me to? | duroey", "个人智能体该介绍我认识谁？｜duroey"),
        t("DSH Study Tree — Branch conversations in DeepSeek Harness | duroey", "DSH Study Tree｜在 DeepSeek Harness 里划词创建会话分支 · duroey"),
    ]
    descs = [
        t("I’m duroey. Typeless got me into dictation. I built MyType and now study full-duplex multimodal AI. My projects, writing and contributions to Open Skydive and DeskDive.", "我是 duroey。从用 Typeless、做 Mac 语音输入法 MyType，到研究全双工多模态交互。这里有我的经历、作品，以及给 Open Skydive 和 DeskDive 提交的代码。"),
        t("How using Typeless led me to build MyType, a Mac dictation app, and why “Wait, change this line” got me thinking about speech, vision and full-duplex interaction.", "用上 Typeless 之后，我在 Type4Me 的基础上做了 Mac 语音输入法 MyType。从开口找回编程会话，到让 AI 边说边听、看懂我指的那行代码，我是怎么走到全双工多模态的？"),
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

    launch = mytype + "/commit/d863516a3b7cbfe36adde0603716f317d1a4d399"
    wake = mytype + "/commit/a1b89cbcad515819bb2871e69b3c53d776f32585"
    focus = mytype + "/commit/ca0fe7c055b5add6c07ab01ae8e8d9dc02851391"
    upstream = link("https://github.com/joewongjc/type4me", "Type4Me")
    art(1, t("Personal notes · MyType", "随笔 · MyType"), story_title(t), [
        ("lead", t(
            "One thing I liked about Typeless was that I could get the first sentence wrong.",
            "我喜欢用 Typeless，有个很简单的理由。第一句话说错了也没关系。")),
        ("p", t(
            "When I sit down to explain a problem to an AI, I’ll often have a rough idea of what happened, what I tried and where I got stuck. Put a keyboard in front of me and I start polishing the opening sentence. A few edits later, I’ve lost the detail I sat down to explain.",
            "比如我想跟 AI 讲一个刚碰到的问题。刚才做了什么，试过哪几种办法，卡在哪一步，我脑子里大概是有的。可一动手打字，我就开始琢磨第一句该怎么写。删掉半句，换个说法，再读一遍。哎，刚才有个特别重要的细节，是什么来着？")),
        ("p", t(
            "Talking works the other way round for me. I start in the middle, back up, change my mind. Sometimes it takes three sentences to figure out how the first one should go. With voice dictation I can do all of that right in the text box and edit once the thought is out.",
            "说话的时候，我可以从中间讲起，想起漏了什么就往回补。有时候讲到第三句，我才知道第一句该怎么说。语音输入法让我在原来的输入框里就能这么干。先把想法讲完，再收拾这一段话。")),
        ("h2", t("Two changes on the same evening", "同一个晚上，我给输入法改了两处")),
        ("p", t(
            "The more I dictated, the more I noticed what I was doing with my hands. I’d stop to think, then reach for a shortcut to start talking again. And before I could ask a coding agent to pick up where we’d left off, I’d have to track down the right project and the right window.",
            "说得多了，我发现自己还是老得伸手去够键盘。停下来想了一会儿，想好下一句，又得按一下快捷键。想让写代码的 AI 接着昨天的活儿干，开口之前，还得先翻出昨天那个项目，找对窗口。")),
        ("p", t(
            f"I started building {link(mtcode, 'MyType')} on top of {upstream}, an open-source Mac dictation app. Looking through the early commits, I found both of those little annoyances on the evening of June 4.",
            f"我在 Mac 上找到了开源的 {upstream}，在它的基础上做了 {link(mtcode, 'MyType')}。翻了翻早期的提交记录，这两件小事还真是同一个晚上改的。")),
        ("p", t(
            f"At {link(launch, '9:58 p.m.')} I added a way to say a project name and launch Claude Code in its directory. At {link(wake, '10:20 p.m.')} I added automatic dictation. With the cursor in a text field, I could pause, gather my thoughts and start talking again without pressing a key.",
            f"6 月 4 日晚上{link(launch, '九点五十八分')}，我提交了一段代码。说出项目名，电脑就能进到对应的目录里，启动 Claude Code。{link(wake, '十点二十分')}，我又提交了自动听写。光标留在输入框里，我停一停，想好了再开口，手可以一直搭在鼠标上。")),
        ("p", t(
            "I don’t always remember which project a conversation belongs to. I might just remember that a window looked idle while a command was still running in the background. These days I can use MyType’s agent shortcut, describe that symptom and pick the original Codex or Claude Code conversation from the matches. Then I can see the command for myself.",
            "后来我发现，连项目名我也不一定记得。我可能只记得，昨天有个窗口看着没动，命令其实还在后台跑。现在我用 MyType 的 Agent 快捷键说出这个现象，就能从搜到的几条对话里选出当时那条，回到 Codex 或 Claude Code，亲眼看那条命令。")),
        ("h2", t("What the keypress used to tell the computer", "原来，按一下键也在告诉电脑一件事")),
        ("p", t(
            "That keypress used to mean “I’m about to dictate.” Once I took it away, the computer had to guess. Early on I used the volume of the audio. Someone talking next to me could be just as loud as I was. So I added a camera to the decision. In focus mode, MyType now checks " + link(focus, "the sound against what it can see") + ", including my face and whether my mouth is moving.",
            "按下快捷键，其实就是在告诉电脑“我要开始口述了”。把这一步省了，电脑就得自己猜。最早我让它听音量，可旁边的人说话，声音也能跟我一样大。于是我把摄像头用上了。现在开着聚焦听写，MyType 会" + link(focus, "把声音和画面对起来") + "，看看我在不在镜头里、嘴有没有动。")),
        ("p", t(
            "Even if the computer knows it’s me, there’s still a question. Who am I talking to? Try saying this with the cursor in a reply box.",
            "可就算能确定是我在说话，电脑还得弄清楚，我在跟谁说话。比如我点进聊天框，一口气说了这么一句。")),
        ("blockquote", t(
            "“See you at three. Sorry, four. Does that sound too abrupt?”",
            "“明天三点，不对，四点见。这样说会不会太生硬？”")),
        ("p", t(
            "I want my friend to see “See you at four.” I want the AI to answer the question. I’ve switched who I’m talking to without moving the cursor or even taking a breath.",
            "我想写给朋友的只有“明天四点见”。后半句是问 AI 的。光标一直没动，我连气都没换，说话的对象已经换了。")),
        ("p", t(
            "I used that example in " + link(deskdive + "/pull/350", "DeskDive") + ", where I changed the instructions for the live model and added tests. In " + link(open_skydive + "/pull/766", "a proposal for Open Skydive") + " I also had the Mac check that the original text field and selection were still in place before inserting a draft. I want to be the one who presses Send.",
            "为了解决这个问题，我给 " + link(deskdive + "/pull/350", "DeskDive") + " 改了实时模型的指令，补了测试。我还给 Open Skydive " + link(open_skydive + "/pull/766", "提了个改动") + "，让 Mac 在写入草稿之前核对一遍，确认输入框和选区都没变。至于发不发，最后那一下留给我。")),
        ("h2", t("“Wait, change this line.”", "“等一下，改这行。”")),
        ("p", t(
            "Back in that coding window, suppose the AI is explaining how it plans to fix the problem. Halfway through, I see it’s looking at the wrong line. I move the pointer and cut in.",
            "再回到昨天那个写代码的窗口。假设 AI 正跟我讲它准备怎么修，才讲到一半，我就看出来它找错地方了。我把鼠标挪过去，插了一句“等一下，改这行”。")),
        ("p", t(
            "Which line? The camera that helped tell whether I was speaking is facing me. The answer is on my screen, right under my pointer. I want the AI to see what I’m showing it at the instant I say “this.”",
            "哪一行？刚才用来判断我有没有开口的摄像头朝着我，答案却在我眼前的屏幕上。AI 得看到我说“这行”的那一刻，鼠标指在什么地方。")),
        ("p", t(
            "Sometimes I want it to see the result of the edit, too. In " + link(open_skydive + "/pull/765", "Open Skydive") + " I added a way to share a second Mac window alongside the desktop. I can fill the screen with my editor and the AI can still see the preview behind it.",
            "有时我还想让它看到改完的效果。我给 " + link(open_skydive + "/pull/765", "Open Skydive") + " 加了一个功能，可以把桌面和另一个选中的 Mac 窗口一起分享给 AI。这样，我把编辑器铺满屏幕，它还能看到被挡在后面的预览。")),
        ("p", t(
            "And what about “wait”? I already know something is wrong while the AI is still speaking. I want it to hear me then, stop the edit it was about to make and check the line I’m pointing at. By the time it finishes its explanation, the code may already have changed.",
            "还有那句“等一下”。我听到一半就知道它会改错，当然希望它一边说也能一边听，及时停手，跟我确认新指的那行。真要等它把整段话讲完才轮到我开口，代码可能早就改完了。")),
        ("p", t(
            "That’s how I got to full-duplex multimodal interaction. I’m experimenting with two-way calls in MyType using MiniCPM-o. I’m still working out how to connect a spoken correction and a moving pointer to the task running in the background.",
            "这就是我为什么开始研究全双工多模态交互。我已经在 MyType 里用 MiniCPM-o 做了双工通话实验。怎么把那句插话、当时的画面和后台正在执行的动作对上，让任务及时改道，还是我在研究的问题。")),
        ("p", t(
            "Once I’ve walked the AI through a fix, pointing out what to change and explaining why, I’d like to click once and turn that demonstration into a step-by-step guide someone else can follow.",
            "再往前走一步，假如我已经这样带着 AI 改过一遍，指给它看哪里要动，又讲了为什么，那我能不能顺手点一下，就把这次演示整理成别人也能照着做的操作指南（SOP）？")),
        ("p", t(
            "What I liked about Typeless was the freedom to start a sentence before I knew how it would end. I’d like to keep that freedom once the AI has started working.",
            "当初喜欢用 Typeless，是因为我可以先开口，说到一半再想明白。现在，即使 AI 已经动手了，我也想保留这点自由。")),
    ], [
        (mtcode, t("MyType on GitHub", "MyType 源码")),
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
