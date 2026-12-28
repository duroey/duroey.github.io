from pathlib import Path
import os,json,html
out=Path(__file__).resolve().parent/'docs'
root=os.environ.get('BASE_URL','https://duroey.github.io').rstrip('/')
gh='https://github.com/duroey'
email='duroeyli@gmail.com'
work=gh+'/duroey/blob/main/'
brain=work+'projects/second-brain.md'
mytype=gh+'/MyType'
pages=['','mytype/','collaboration/','dsh-study-tree/']
esc=lambda a:html.escape(str(a),quote=True)
def svg(content,size=24,fill='none'):
    return f'<svg aria-hidden="true" viewBox="0 0 {size} {size}" fill="{fill}" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{content}</svg>'
mark=svg('<path stroke-width="3.2" d="M4 16v7M11 11v17M19 4v32M27 13v14M34 16v6"/>',40)
git='<svg aria-hidden="true" viewBox="0 0 24 24" fill="currentColor"><path d="M12 .6A11.7 11.7 0 0 0 8.3 23.4c.58.1.8-.24.8-.55v-2.18c-3.25.7-3.94-1.4-3.94-1.4-.54-1.35-1.3-1.7-1.3-1.7-1.06-.73.08-.71.08-.71 1.18.08 1.8 1.2 1.8 1.2 1.05 1.8 2.74 1.28 3.41.98.11-.76.41-1.28.75-1.57-2.6-.29-5.34-1.3-5.34-5.79 0-1.28.46-2.33 1.21-3.15-.12-.3-.52-1.49.12-3.11 0 0 .98-.31 3.22 1.2a11.1 11.1 0 0 1 5.85 0c2.24-1.51 3.22-1.2 3.22-1.2.64 1.62.24 2.81.12 3.11.75.82 1.21 1.87 1.21 3.15 0 4.5-2.74 5.49-5.35 5.78.42.37.79 1.08.79 2.18v3.21c0 .31.22.66.81.55A11.7 11.7 0 0 0 12 .6"/></svg>'
mail=svg('<rect x="2.2" y="4.4" width="19.6" height="15.2" rx="3"/><path d="m3 6 9 7 9-7"/>')
globe=svg('<circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="4" ry="10"/><path d="M2 12h20"/>')
marks=[svg(f'<rect x="1" y="1" width="46" height="46" rx="13" stroke="none" fill="{bg}"/><g style="color:{color}" stroke-width="2">{d}</g>',48) for bg,color,d in [
('#203dda','#fff','<path stroke-width="2.8" d="M12 21v6m6-12v17m6-22v28m6-21v14m6-11v7"/>'),
('#e1e8ff','#263dbf','<path d="m10 18 14-8 14 8-14 8zM10 24l14 8 14-8M10 30l14 8 14-8"/>'),
('#feeadf','#c54217','<rect x="13" y="12" width="22" height="24" rx="4"/><circle cx="24" cy="21" r="5"/><path d="M21 31h6M9 17h4M9 24h4M9 31h4M35 17h4M35 24h4M35 31h4"/>'),
('#e5eee9','#18674f','<circle cx="15" cy="13" r="3.5"/><circle cx="15" cy="35" r="3.5"/><circle cx="33" cy="13" r="3.5"/><path d="M15 17v14m0-2c0-10 18 1 18-12"/>')]]
def link(url,title):
    return f'<a href="{esc(url)}">{esc(title)}</a>'
for zh in [False,True]:
    def t(en,cn):return cn if zh else en
    lang=t('en','zh-CN')
    base=t('/','/zh/')
    alt=t('/zh/','/')
    thesis=work+t('THESIS.md','THESIS.zh.md')
    mtcode=mytype+t('/blob/main/README.en.md','')
    titles=[t('duroey — MyType, personal AI agents and multimodal interaction','duroey｜MyType、个人智能体与全双工多模态交互'),t('MyType — Find Codex and Claude Code sessions by voice on Mac | duroey','MyType｜在 Mac 上用语音找回 Codex 和 Claude Code 会话 · duroey'),t('Who should my personal agent introduce me to? | duroey','个人智能体该介绍我认识谁？｜duroey')]
    descs=[t('I’m duroey. I build MyType for macOS and explore full-duplex multimodal interaction, verifiable agent memory and how independent builders find each other.','我是 duroey。我在做 macOS 语音工作台 MyType，研究全双工多模态交互、可验证的个人记忆，以及怎样让独立创造者找到彼此。'),t('How MyType combines dictation, audiovisual speech detection, session search and task handoff across Codex, Claude Code and Antigravity.','从语音输入到 Agent 工作台。MyType 如何结合视听聚焦听写、Codex 与 Claude Code 会话检索、原窗口直达与任务交接。'),t('An example of how a personal agent could discover complementary work, check an assumption and ask both people before an introduction.','当工作记录能揭示一个人的能力，却无法说明他还愿不愿意继续做，个人智能体该怎样确认意愿、寻找互补并促成共同创造？')]
    titles.append(t('DSH Study Tree — Branch conversations in DeepSeek Harness | duroey','DSH Study Tree｜在 DeepSeek Harness 里划词创建会话分支 · duroey'))
    descs.append(t('How I use dsh-study-tree to explore a question in a new DeepSeek Harness session and return to the passage where it came up.','用声音采集和采样率的例子演示 dsh-study-tree 如何在 DeepSeek Harness 里从一段回答派生新对话，继续追问，再回到原文。'))
    def page(ind,content):
        path=pages[ind]; loc=root+base+path
        person={'@type':'Person','@id':root+'/#duroey','name':'duroey','url':root+'/','sameAs':[gh],'email':'mailto:'+email,'knowsAbout':['Personal AI agents','Full-duplex multimodal interaction','Agent memory','Human–AI collaboration','macOS development']}
        schema={'@context':'https://schema.org','@type':'Article' if ind else 'ProfilePage','url':loc,'inLanguage':lang,'name':titles[ind],'description':descs[ind]}
        if not ind: schema['mainEntity']=person
        else: schema.update(author=person,headline=titles[ind],mainEntityOfPage=loc,image=root+'/assets/cover.png')
        ht=f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(titles[ind])}</title>
<meta name="description" content="{esc(descs[ind])}">
<meta name="author" content="duroey">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#fbfcfd">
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
<meta property="og:image" content="{root}/assets/cover.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="/assets/mark.svg">
<link rel="preload" href="/assets/dm-sans.woff2" as="font" crossorigin>
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
<header class="wrap">
<a href="{base}" class="wordmark">{mark}duroey</a>
<nav aria-label="{t('Main','主要导航')}">{link(base+'#projects',t('Projects','项目'))}{link(base+'collaboration/',t('Research','研究'))}{link('#contact',t('Contact','联系'))}</nav>
<div class="right"><a class="gh" href="{gh}" aria-label="duroey on GitHub">{git}GitHub</a><a class="lang" href="{alt+path}" lang="{t('zh-CN','en')}">{globe}{t('中文','English')}</a></div>
</header>
<main class="wrap">{content}</main>
<aside id="contact"><div class="wrap"><h2>{t('What are you building?','你在做什么？')}</h2><div><p>{t('I’d like to meet people building voice interfaces, personal agents and tools for collaboration. Tell me about a problem you’re trying to solve, or send me something I can try.','我想认识做语音交互、个人智能体和协作工具的人。欢迎从一个正在解决的具体问题聊起，也可以直接发来一个能上手试的原型。')}</p>{link('mailto:'+email,email)}</div></div></aside>
<footer class="wrap">{link(base,'duroey')}<div>{link(thesis,t('Full thesis','完整构想'))}{link(gh,'GitHub')}{link(alt+path,t('中文','English'))}</div></footer>
</body></html>'''
        file=out/base.strip('/')/path/'index.html'; file.parent.mkdir(exist_ok=True,parents=True); file.write_text(ht)
    entries=[
    ('MyType',t('macOS · Swift · Open source','macOS · Swift · 开源'),t('I can describe a task out loud, find the original Codex, Claude Code or Antigravity session, and pick up where I left off. I use it every day on my Mac.','我用语音描述一件事，找回昨天的 Codex、Claude Code 或 Antigravity 会话，直接回到当时的窗口接着做。这是我每天在 Mac 上使用的语音工作台。'),base+'mytype/',t('Explore MyType','了解 MyType')),
    ('Second Brain',t('Python · SQLite · Prototype','Python · SQLite · 私有原型'),t('A local tool that turns corrections in agent conversations into hypotheses I can check. It keeps the original evidence and tests what changes when one source is removed.','我把会话里的纠错整理成可验证的猜想，保留原文依据。拿掉其中一条来源后，这个跨项目的联系还成不成立？'),brain,t('Research notes','研究笔记')),
    (t('Desk companion','桌面伴侣'),t('ESP32-S3 · Prototype','ESP32-S3 · 硬件原型'),t('When a call takes over the Mac’s microphone and camera, my agent needs its own way to see and hear. This desk prototype pairs a camera, mic and touch display with MyType.','当视频会议占用电脑的麦克风和摄像头，智能体需要独立的感知入口。我把摄像头、麦克风和触摸屏接到 ESP32-S3 上，与 MyType 配合使用。'),thesis,t('Hardware notes','硬件构想')),
    ('dsh-study-tree',t('TypeScript · Open source','TypeScript · 开源'),t('A plugin for DeepSeek Harness that lets me branch a conversation, explore a side question and return to the point where my thinking split.','使用 DeepSeek Harness 时，我经常想从一个问题岔出去，再回到最初的分歧点。这个插件把这些分支整理成一棵会话树。'),base+'dsh-study-tree/',t('Explore Study Tree','了解学习导航'))]
    controls=[(t('Voice','表达'),t('Can I change my mind while the agent is working?','智能体动手之后，我还能随时改主意吗？')),(t('Memory','记忆'),t('Which corrections should carry over to the next task?','这次纠正过的事，哪些值得带到下一次？')),(t('Connection','协作'),t('Who is already working toward the same goal?','谁已经在为同一个目标而努力？'))]
    btns=''.join(f'<button type="button" aria-pressed="{str(i==0).lower()}" data-copy="{esc(x[1])}">{x[0]}</button>' for i,x in enumerate(controls))
    rows=''.join(f'<article class="entry"><div class="name">{marks[i]}<div><h3>{title}</h3><span class="kind">{kind}</span></div></div><p>{desc}</p>{link(url,lbl)}</article>' for i,(title,kind,desc,url,lbl) in enumerate(entries))
    page(0,f'''
<section class="intro"><div>
<div class="kicker">{t('Personal AI & interaction','个人智能体与多模态交互')}</div>
<h1>{t('I build tools for','我希望每个人都能')}<em>{t('thinking out loud.','边想，边说，边创造。')}</em></h1>
<p class="lede">{t('I’m duroey. I build voice interfaces and study how personal AI agents can learn what matters to us and help us find people to build with.','我是 duroey。我做语音交互工具，也在研究个人智能体如何从真实工作中发现我们在乎什么，帮我们找到愿意一起做事的人。')}</p>
<div class="links"><a class="button" href="#projects">{t('Explore projects','看看项目')}</a><a class="mail" href="mailto:{email}">{mail}{t('Email me','邮件联系')}</a></div>
</div>
<figure><canvas id="field" width="1252" height="820" aria-hidden="true"></canvas><div role="group" class="modes" aria-label="{t('Research questions','研究问题')}">{btns}</div><figcaption aria-live="polite" id="caption">{controls[0][1]}</figcaption></figure></section>
<section id="projects"><div class="headline"><h2>{t('Selected projects','我做的项目')}</h2>{link(gh+'?tab=repositories',t('All repositories','全部代码仓库'))}</div>{rows}</section>
<section class="note"><div><div class="kicker">{t('Research question','研究问题')}</div><h2>{t('Who should my personal agent introduce me to?','个人智能体该介绍我认识谁？')}</h2></div><div><p>{t('Two people keep solving the same problem. One wants to spend the next year on it. The other would gladly hand it off tomorrow. What would an agent need to know before it introduced them?','两个人反复在解决同一类问题。一个愿意再花一年做下去，另一个明天就想交给别人。要介绍他们认识，智能体还需要知道什么？')}</p>{link(base+'collaboration/',t('Read the research note','阅读研究笔记'))}</div></section>
<script defer src="/assets/field.js"></script>''')
    def art(ind,tag,title,items,refs):
        body=f'<article class="article"><div class="kicker">duroey / {tag}</div><h1>{title}</h1>'
        for typ,txt in items:
            body+='<p class="first">'+txt+'</p>' if typ=='lead' else f'<{typ}>{txt}</{typ}>'
        page(ind,body+'<div class="refs">'+''.join(link(url,lb) for url,lb in refs)+'</div></article>')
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
    tree=gh+'/dsh-study-tree'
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
locs=[root+pre+suffix for pre in ['/','/zh/'] for suffix in pages]
(out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{s}</loc></url>\n' for s in locs)+'</urlset>\n')
(out/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {root}/sitemap.xml\n')
(out/'404.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><link rel="stylesheet" href="/assets/style.css"><title>Page unavailable · duroey</title></head><body><main class="article wrap"><h1>Page unavailable</h1><p><a href="/">duroey · Home</a> &nbsp; <a href="/zh/" lang="zh-CN">中文主页</a></p></main></body></html>')
