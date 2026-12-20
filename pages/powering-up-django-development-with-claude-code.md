---
title: Powering up Django development with Claude Code
timestamp: 2026-12-20T10:30:01
author:
published: true
description:
tags:
---

Kernighan's law, stated by the legendary programmer Brian Kernighan, observes that: "Everyone knows that debugging is twice as hard as writing a program in the first place. So if you're as clever as you can be when you write it, how will you ever debug it?"

The original intention of that statement was to argue for simple code. If you write fancy, clever code, then you are going to need to be extra clever when you need to fix it.

Now imagine debugging someone else's fancy, clever code. Even harder, right?

Despite all the hype and promise of LLM-based coding tools, the code they produce is often questionable. It's bad enough that a whole new profession has sprung up - The Vibe Code Cleanup Specialist. If Kernighan's law holds true then what does it mean for these specialists? Vibed code is full of technical debt - puzzling architectural choices, convoluted algorithms, absurd tests (or no tests at all), badly repeated, highly coupled code... technical debt as far as the eye can see.

All that being said, I kinda love working with LLMs when writing code. And there are ways to guide these tools to get them to be very helpful. A lot comes down to careful prompting, strategic guardrails and healthy skepticism. A lot comes down to using the right tool at the right time and building up capabilities in a structured, intentional way.

I'm happy to report that I've been doing a lot of Django work lately. And that Claude Code is my (mostly) trusty sidekick.

In this talk, I'll be giving you a peak into how I use it and what I watch out for. This is a zero-hype talk, I'll share techniques I actually rely on and pitfalls I watch out for.

## Speaker:

[Sheena O'Connell](https://www.linkedin.com/in/sheena-o-connell-0bb72527/)

Python Software Foundation Director and Founder of [Prelude.tech](https://prelude.tech/)

My early career was 100% dedicated to software engineering - I worked as an individual contributor and team lead over multiple projects, mostly startups.
I've always had a passion for education and, roughly 6 years ago, made that my primary focus. I built up a very successful non-profit bootcamp focused on launching careers.

I then took everything I learned and used it to found [Prelude.tech](https://prelude.tech/) - Prelude focuses on professional training: We offer advanced Python and LLM training, and provide "soft skills" training to teams who are struggling to work together.
I am quite involved in the global Python community and was recently elected to the board of directors for the Python Software Foundation



{% youtube id="JFqvZfpvW5Y" file="2026-12-20-Powering-up-Django-development-with-Claude-Code-Sheena-OConnell.mp4" %}


## Links and Notes


* [Future Code Maven events](https://live.code-maven.com/)
* [Python Maven on LinkedIn](https://www.linkedin.com/showcase/python-maven/home/?viewAsMember=true)
* [AI Maven on LinkedIn](https://www.linkedin.com/showcase/ai-code-maven/home/?viewAsMember=true)
* [Sheena O'Connell](https://www.sheenaoc.com/)
* [Sheena O'Connell on LinkedIn](https://www.linkedin.com/in/sheena-o-connell-0bb72527/)
* [Prelude.tech](https://prelude.tech/)
* [Django](https://www.djangoproject.com/)
* [Python Software Foundation](https://www.python.org/psf-landing/)
* [PyCon South Africa](https://za.pycon.org/)
* [PyCon Africa](https://africa.pycon.org/)
* [Guild of Educators](https://guildofeducators.org/)

* User-invokable skill (as opposed to model-invokable)
* What are examples of these small improvements
* LMS like Moodle?
* A question, how much of the genreated code do you read, and at what points during the process?
* Thhank you very much Sheena it was a great webinar
* Will you be opensourcing that dashboard?
* Are you familiar with Conductor?
* It uses worktrees for parallel agentic development
* https://python.code-maven.com/powering-up-django-development-with-claude-code
* Thanks for showing us how you use Claude with Django. I'm curious about what comes next: how do you handle deployment? Do you also use Claude to connect your app to a domain and set up the cloud side, or do you do that part yourself
* What method do you use to offload compute from your computer to the cloud when you're running low on RAM?
* I gotta go. Really enjoyed it. THANK YOU
* Thanks a lot! Looking forward to future talks

## Timestamps

* 00:00 Introduction by Gabor Szabo
* 01:28 Introduction by Sheena O'Connell
* 02:19 AI Fatigue


## Transcript

1
00:00:02.110 --> 00:00:02.800
Gabor Szabo: So…

2
00:00:02.800 --> 00:00:03.230
Sheena: Alright.

3
00:00:03.230 --> 00:00:21.079
Gabor Szabo: Hello, and welcome to this event, to this Code Maven event again, which is partially Python, partially AI. My name is Gabor Szabo, I'm organizing these events, and if you are following the… if you're watching this on YouTube, then

4
00:00:21.080 --> 00:00:27.370
Gabor Szabo: First of all, welcome, and note that below the video, you will find a link

5
00:00:27.370 --> 00:00:43.209
Gabor Szabo: to various notes and links about this event, for example, to the… how to connect with Sheena, the speaker, and let me use this opportunity to thank you, Sheena, for agreeing to give this presentation here.

6
00:00:43.210 --> 00:00:49.909
Gabor Szabo: And welcome, and welcome everyone who has joined us, with us here.

7
00:00:50.200 --> 00:01:02.900
Gabor Szabo: You have the opportunity, as I mentioned earlier, to ask questions. If you're watching it on Zoom, then, well, that you can't do that on live, but maybe you can join us at,

8
00:01:02.900 --> 00:01:10.449
Gabor Szabo: upcoming event. You can find the link to the upcoming events below the video as well, and then you can join and ask questions.

9
00:01:10.710 --> 00:01:13.759
Gabor Szabo: And have, and participate in the discussion.

10
00:01:14.270 --> 00:01:15.660
Gabor Szabo: And so…

11
00:01:16.070 --> 00:01:26.650
Gabor Szabo: I think that's enough for the introduction. I don't have much else to say. Again, thank you, Sheena, for accepting the invitation, and the stage is yours.

12
00:01:27.390 --> 00:01:29.910
Sheena: Okay, thank you so much, thanks for the invite.

13
00:01:29.980 --> 00:01:48.879
Sheena: Yeah, so I'm gonna be talking about, getting started with Agentic engineering. I'm using Django quite a lot, and an earlier version of this talk was quite Django-specific, but honestly, the techniques and whatnot that I'm going to be talking about are quite, flexible.

14
00:01:48.880 --> 00:01:54.940
Sheena: I do think that there are some foundations that are common that you can use wherever you want to use them.

15
00:01:54.940 --> 00:02:09.760
Sheena: So, for people who are early in their journey, you're probably facing some AI fatigue, it's a thing right now, and so it's kind of hard to know where to get started, and so what I'm going to do is take you through the progression that I followed.

16
00:02:09.830 --> 00:02:18.320
Sheena: And I'm not saying it's the right way or the only way, but it worked for me, and it got me to where I am, and please steal what you'd like to steal from this approach.

17
00:02:18.500 --> 00:02:36.850
Sheena: Yeah, so AI fatigue, it's a thing. I saw some nodding… nodding heads when I mentioned it. There's always new tools and new techniques and all these, like, fancy influencer people who are telling you… telling you about their epic results and their, like, parallel sub-agent teams and stuff, and it's…

18
00:02:36.850 --> 00:02:51.960
Sheena: kind of hard to pass what, all these things mean, and when they come into play, and when you need to care about what, and it's fairly normal to feel like you're falling behind. And if you are early on your journey, it's not clear where to start.

19
00:02:51.960 --> 00:03:09.080
Sheena: Because you'd be tempted to say, like, cool, I want to start with the latest, greatest stuff, but you might just end up running in the wrong direction very quickly, if you don't do things, in a very intentional way. So, yeah, there's just a lot that's not well-defined.

20
00:03:09.140 --> 00:03:25.500
Sheena: Yeah, so I'll share my approach, I'll share my thinking behind my approach. Again, like, I do think that there's definitely… like, I've made mistakes along the way, I've learned some lessons along the way, and I'm still refining things, so it's not the final word in any way.

21
00:03:25.570 --> 00:03:31.129
Sheena: Alright, so who am I? I'm Sheena, hi. I have a lot of interests.

22
00:03:31.250 --> 00:03:34.539
Sheena: I too am a dog person, yeah?

23
00:03:34.540 --> 00:03:54.049
Sheena: I'm one of the directors of the Python Software Foundation, so if you're not aware of that foundation, I'll talk about it a little bit later, you should know about it. I do a lot of Python conference organizing and that kind of thing, so my home conference is PyCon South Africa, I chaired PyCon Africa.

24
00:03:54.050 --> 00:04:00.459
Sheena: Last year, and I got involved in a bunch of other ones as well. I…

25
00:04:00.490 --> 00:04:19.509
Sheena: I'm mostly about education, so I started life as an engineer, as a software developer, and I did a lot of fintech stuff, but my heart's always been in teaching, and so I spent about 5 years working for a non-profit learning-to-earning boot camp in South Africa, so basically found high-potential people.

26
00:04:19.510 --> 00:04:34.579
Sheena: hired them to learn, and got them real jobs, and that was really cool. Founded a thing called the Guild of Educators. It's a free and online community for people who teach code. I think we have a lot to talk about these days.

27
00:04:34.580 --> 00:04:57.359
Sheena: And then, you know, I start a lot of things. Prelude is a company that I run that, does different types of training, so Django training. Joseph mentioned that he has attended one of my workshops before, and currently, I am offering more coaching than workshops at the moment, because things are changing so quickly, and so it's, it's just better.

28
00:04:57.360 --> 00:04:58.320
Sheena: And…

29
00:04:58.590 --> 00:05:16.309
Sheena: In South Africa, I'm now working on, First Class Training, which is a company that does aviation training, using tools that I developed with the techniques that I'm showing you today. So we just got approved by the Civil Aviation Authority to use our stuff, like, a couple of… last week, Thursday. So…

30
00:05:16.440 --> 00:05:20.509
Sheena: the techniques that I'm using have,

31
00:05:20.710 --> 00:05:40.139
Sheena: have built some, like, pretty fantastic things from scratch that are, yeah, used in industry. All right, so, the PSF, the… that's the Python Software Foundation, spent a bunch of time with that. It is the organization behind the Python programming language, so the Python,

32
00:05:40.700 --> 00:05:59.870
Sheena: packaging index, that's the largest packaging system in the world, and the PSF looks after that. We look after the communities and a bunch of other things, so we promote, protect, and advance the Python programming language, work to keep it secure, and try to

33
00:05:59.920 --> 00:06:15.739
Sheena: build diversity. So, there's a lot of, supporting smaller communities and things like that. So, who knew about PSF before now? I just want to get a show of hands. Okay, cool, just a couple of people. All right, yeah, it's worth knowing about.

34
00:06:15.880 --> 00:06:35.219
Sheena: like, the fact that Python is secure is because people make donations to the PSF, and then the PSF can put resources towards making Python secure, so it's worth knowing about and supporting. Yeah, so, before we started recording, we did have a little bit of a round of introductions, but I just wanna…

35
00:06:35.370 --> 00:06:48.899
Sheena: ask a couple of more focused questions. It's a show of hands. Who here has written an Agent's MD or a ClaudeMD file before? Can I just get show of hands? Okay. All right, sweet. So, so most people, okay?

36
00:06:48.900 --> 00:06:55.570
Sheena: Who's created a custom skill or command in whatever tool they're using? Okay, cool, cool.

37
00:06:55.870 --> 00:07:00.350
Sheena: Alright, fewer hands. Who has installed a plugin?

38
00:07:00.700 --> 00:07:03.069
Sheena: Like an agent plugin.

39
00:07:03.190 --> 00:07:04.080
Sheena: Okay.

40
00:07:04.570 --> 00:07:20.489
Sheena: Not a lot, and probably nobody has made one from scratch because nobody's installed one, okay, alright? Who feels a little overwhelmed by all this stuff? Okay, cool. Many, many ads. Okay, cool. So, it does seem like we're…

41
00:07:20.490 --> 00:07:27.209
Sheena: Like, we've got a broad, spread of people and experiences, so I'm just gonna give a little bit of terminology up front.

42
00:07:27.210 --> 00:07:43.849
Sheena: So, AgentsMD or ClaudeMD file, that is a perfectly normal markdown file, and whenever, like, if you're using ClaudeMD, or OpenCode, Claude, or OpenCode, or whatever other, like, coding hardness you use, it'll load that

43
00:07:43.940 --> 00:07:47.900
Sheena: into context on every single conversation.

44
00:07:48.060 --> 00:08:02.030
Sheena: A skill is something that doesn't get loaded into every single conversation, it's just in time knowledge. So you can say, alright, we've got this full-stack Django application, and it's got some cool front-end stuff over here, and some models over there, and we like to test things like this.

45
00:08:02.140 --> 00:08:04.590
Sheena: You don't need all of that information.

46
00:08:04.600 --> 00:08:22.760
Sheena: all of the time. You'll say, okay, cool, when I'm working on the front end, load this information. When I'm working on my models, load this information. If I want to do something on the admin panel, load that information. So a skill is also just a markdown file, that gets loaded as you need it, so it's like lazy loading.

47
00:08:22.940 --> 00:08:32.410
Sheena: A command is also just a markdown file. It's like a skill, except you decide when you want to do it, so you can say, alright, I want you to…

48
00:08:32.409 --> 00:08:45.410
Sheena: make this pretty, or I want you to check that these tests are right, or implement this function using TDD, or whatever. You can have specific commands that you call when you want to, so you can have some control over the process.

49
00:08:45.540 --> 00:09:00.519
Sheena: A plugin is just a collection of these things, so it's a bunch of markdown files, and maybe some scripts and things like that, and you can install the whole plugin, that comes with all… so it's all sorts of batteries included. So, in… in theory, it's… it's simple, it's just like…

50
00:09:00.540 --> 00:09:09.440
Sheena: markdown that gets loaded into context at different times, and you can combine it in different ways. Alright, so…

51
00:09:09.640 --> 00:09:26.909
Sheena: Making a good plugin is kind of difficult. Like, if you're working on a big project, you'll probably come up with a bunch of skills and things over time, and maybe you'll want to share those. So, personally, I've run a couple of different Django projects, and so I've got a specific stack that I

52
00:09:26.910 --> 00:09:51.440
Sheena: use a lot, Joseph mentioned it earlier, I'm still using the same stack, it's, for, like, the front end, so there's Tel in there, there's HTMX, HTMX is brilliant, Alpine.js, Playwright for testing, and I have certain good practices for these, and they're just baked into this plugin. Now, whenever I start a new project, then I can use that same plugin, and then I know that things will happen

53
00:09:51.440 --> 00:09:55.469
Sheena: the way I want them to happen. And if my best practices evolve.

54
00:09:55.540 --> 00:10:01.520
Sheena: then I can just improve the plugin, and then everything gets that knowledge. So that's really nice.

55
00:10:01.620 --> 00:10:09.979
Sheena: But if you want to make it good, you end up spending a lot of time just polishing your markdown, and polishing your markdown, and making it just so. And…

56
00:10:10.370 --> 00:10:21.320
Sheena: can eventually get to a point where you're like, am I writing code, or am I running… writing Markdown? Am I chasing some diminishing returns here? And that's normal, and in fact.

57
00:10:21.430 --> 00:10:30.200
Sheena: when you are chasing diminishing returns, it's actually a good place to be. But we'll talk about that a little bit more later. So…

58
00:10:30.560 --> 00:10:39.939
Sheena: One thing that's good to know is that there are many plugins that exist on the internet that you can just use. There are marketplaces, other things, and you can just

59
00:10:39.940 --> 00:10:41.460
Sheena: Like, install stuff.

60
00:10:41.460 --> 00:11:00.509
Sheena: Which is fantastic and convenient. So other people have, already polished the markdown for you, and they're already using all the latest cool features, and they've got all the, like, workflows and hooks and all the batteries included, and that's great. And there's lots of contributors and lots of feedback, and so…

61
00:11:00.520 --> 00:11:03.410
Sheena: When you want to do something significant, it's…

62
00:11:03.480 --> 00:11:11.300
Sheena: there's often stuff out there that'll work for you. I mean, open source is still a thing, even in Markdown land. But…

63
00:11:11.490 --> 00:11:17.630
Sheena: When it comes to, when it comes to building on your own project.

64
00:11:17.870 --> 00:11:21.670
Sheena: your setup should very much depend on your own needs. So…

65
00:11:21.680 --> 00:11:36.400
Sheena: your project is a unique and special snowflake, just like everybody else's. There are certain things that you need to insist on that other projects won't need to insist on. Like, if you were writing code for, I don't know, some kind of…

66
00:11:36.400 --> 00:11:45.969
Sheena: physical infrastructure, like a power grid or something like that, you would need a certain amount of verification. And if you're making the new Angry Birds, you would need somewhat less.

67
00:11:45.970 --> 00:12:00.519
Sheena: And that level of verification is expensive, even if the AI is doing it for you. And so, like, taking an off-the-shelf plugin and just saying, we'll do it this way, it still needs to be something that is a very intentional decision.

68
00:12:00.600 --> 00:12:16.639
Sheena: Yeah, so your architecture and your norms matter, when deciding what to use off the shelf and what to make yourself. Your stack matters, your structures matter, your idioms matter, your own version of best practices matter, because there is no one set of best practices that's…

69
00:12:16.760 --> 00:12:21.560
Sheena: work for everyone. And so… A lot comes down to, like.

70
00:12:21.990 --> 00:12:27.699
Sheena: how much do you need to trust your code? So if you are…

71
00:12:28.780 --> 00:12:48.530
Sheena: writing some code by hand, you would write some tests for the code, but you would also run through the code yourself, you'd probably, like, if you're building some kind of full-stack thing, you'd probably click around and make sure it behaves the way you want it to behave, maybe you package that into some kind of test, and you'd have ways of trusting the code, like.

72
00:12:48.530 --> 00:12:55.089
Sheena: You processed all the code through your own head, and so there's a default level of trust, and then you build guardrails on top of that.

73
00:12:55.130 --> 00:12:59.840
Sheena: all guardrails up front, and you have a default level of trust.

74
00:13:00.610 --> 00:13:10.400
Sheena: when it comes to having an AI write your code for you, you need to figure out how… how much trust you need, and how you're going to validate that.

75
00:13:10.740 --> 00:13:13.299
Sheena: You also need to think about maintainability.

76
00:13:13.400 --> 00:13:14.470
Sheena: So…

77
00:13:16.160 --> 00:13:29.830
Sheena: If you start a project from scratch, it's a greenfield project, you have a blank slate, and you just want to build out some, like, minimum viable product, it's often, like, not… it's not a ton of effort in a way, because you don't need to…

78
00:13:29.980 --> 00:13:44.089
Sheena: fights against technical debt. For any serious project, the real cost comes when the thing grows and becomes a brownfield project. So, maintenance, fighting against your own previous bad decisions,

79
00:13:44.120 --> 00:13:52.219
Sheena: building more things onto the system that need to play nicely with what you built before. Like, that is where the cost is. That is where the effort is.

80
00:13:52.440 --> 00:13:56.120
Sheena: Now… with AI, it is…

81
00:13:56.640 --> 00:14:13.800
Sheena: quite, actually, yeah, in general, if you are willing to cut some corners when you're building your outer greenfield project, and just, like, accept a bunch of technical debt, it's much cheaper and easier to build up front. But then it becomes more difficult to maintain.

82
00:14:13.930 --> 00:14:14.810
Sheena: Now.

83
00:14:15.450 --> 00:14:27.099
Sheena: what if we wanted to just build our greenfield projects using AI? Things get a little different. Now, just another point on this, like, technical debt.

84
00:14:27.180 --> 00:14:46.680
Sheena: Many people say technical debt is bad. Bad. It's just, like, a naughty word. But it's… debt as itself is not bad. I mean, if you took out a debt to buy a home, you probably did that very intentionally, and you have, decided that the interest is worthwhile. Technical debt is the same. Sometimes…

85
00:14:46.680 --> 00:14:58.079
Sheena: Sometimes you need to take out a debt, and you need to make a plan for paying it down. With technical debt, back in the before times, the interest that you paid was time and pain and instability.

86
00:14:58.320 --> 00:15:14.760
Sheena: and you as a software engineer would just need to deal with that. But now, you have an AI that can deal with that, and it doesn't feel pain, I think, probably, but it'll deal with all the instability, and it will fix things. And so.

87
00:15:15.030 --> 00:15:25.300
Sheena: if you make your greenfield project really, really quickly using AI, then what does it mean for the longer-term maintenance costs? Like, how careful do you actually need to be?

88
00:15:25.500 --> 00:15:26.550
Sheena: Now…

89
00:15:26.910 --> 00:15:39.639
Sheena: LLMs will deal with the technical debt, so maybe you don't need to be that careful. Maybe you can just, like, throw some code, vibe some stuff up, and if it works, the AI will fix it, they'll get better anyway.

90
00:15:40.100 --> 00:15:44.449
Sheena: But… But, this is a big but,

91
00:15:44.920 --> 00:15:53.120
Sheena: LLMs are pattern matching machines, and so if you give it messy code, you've given it messy context, and it will match that pattern.

92
00:15:53.120 --> 00:16:04.950
Sheena: And so, I think you actually need to be a little bit more strict on technical debt than before, because otherwise it tends to compound and get out of hand. These things tend to take shortcuts, and so you've got to think about, like.

93
00:16:05.160 --> 00:16:14.990
Sheena: what is the… what are the patterns it needs to follow? And so, some of the patterns will be embedded in the code, and some of it will be embedded in your skills and whatnot.

94
00:16:15.050 --> 00:16:17.570
Sheena: They amplify the debt.

95
00:16:17.590 --> 00:16:31.759
Sheena: And some projects just don't work if the code is spaghetti. So, I'll give you an example. I'm writing something that's like a framework that other projects need to depend on, and so it needs quite a stable interface that other things depend on.

96
00:16:31.760 --> 00:16:37.979
Sheena: And so, maintaining the stability and clarity of that interface is really, really critical.

97
00:16:38.060 --> 00:16:54.450
Sheena: And so if I just, like, introduce debt there, then everything that depends on it externally starts to suffer. And so, like, there are some places where debt is okay, and some places where it's just like, no, this is gonna… like, there's a chain of dominoes, and they're all gonna fall.

98
00:16:54.550 --> 00:16:57.070
Sheena: So…

99
00:16:57.810 --> 00:17:11.190
Sheena: that's all tricky. And the other thing that's tricky is that, like, if you overuse an LLM up front, you become quite out of touch with the code itself. So you… so this is… this is pretty normal, like.

100
00:17:11.569 --> 00:17:25.069
Sheena: back in the before times, when you wrote all the code by hand, you'd process a lot of things in your head, and you'd think about it, and you'd think about it, and you'd come back to it, and you'd revisit things, and refactor things, and so you had a good understanding of things. And now.

101
00:17:25.150 --> 00:17:40.829
Sheena: even if you write all the code yourself, I mean, even if you read all the code yourself, you don't have a perfect memory, probably, and so that also gets a little bit out of hand, and you… it's natural to get out of touch with the code. And so.

102
00:17:41.010 --> 00:17:43.989
Sheena: you need ways around that as well. So…

103
00:17:45.130 --> 00:18:04.609
Sheena: So it's tricky. Like, LLMs are a little bit like junior devs, they'll solve a problem quickly with a big hammer. They'll introduce fanciness and scope creep. They don't necessarily have the long-term vision, the restraint. You do still need restraint. Scope creep matters a lot, still.

104
00:18:05.180 --> 00:18:15.749
Sheena: they don't know how to make things clear, and their own work will be based on their own scope creep and bad decisions and technical debt. So…

105
00:18:17.080 --> 00:18:33.430
Sheena: So, yeah, like, in the end, whether you're using an LLM or not, you, as a software developer, you need to be the person who's responsible for the code that you produce, no matter how you produce it. Okay, so that was, like, kind of philosophical. I'm gonna get into the more technical…

106
00:18:33.590 --> 00:18:41.459
Sheena: bits now, and some… some concrete steps. I just want to, like, give a bit of space if anybody has any questions up until this point.

107
00:18:44.930 --> 00:18:49.499
Sheena: your comments as well, if you're like, I disagree, then I'll be like, thank you for disagreeing.

108
00:18:49.950 --> 00:18:50.949
Sheena: It's all good.

109
00:18:51.180 --> 00:18:53.839
Sheena: Heh, let us learn together.

110
00:18:54.240 --> 00:18:58.340
Sheena: Okay, cool, cool. Alright, so, I haven't…

111
00:18:58.340 --> 00:19:10.990
Gabor Szabo: I have a… I sort of… I'm not really… it's not really a question, or maybe it is. You mentioned at the beginning the agent and the file, and then by the time I found the button to… to raise my hand, you went… we were two slides.

112
00:19:10.990 --> 00:19:11.949
Sheena: Oh, okay, cool.

113
00:19:11.950 --> 00:19:16.900
Gabor Szabo: But the… but the… So, yeah…

114
00:19:17.060 --> 00:19:20.190
Gabor Szabo: Actually, yeah, if you go back, that's also fine, I can ask her.

115
00:19:20.190 --> 00:19:21.799
Sheena: It was maybe there.

116
00:19:21.800 --> 00:19:29.170
Gabor Szabo: Yeah, yeah. So, first of all, the command, that's basically what we call prompt, right? That's the same… or is that something.

117
00:19:29.170 --> 00:19:29.530
Sheena: Honda.

118
00:19:29.530 --> 00:19:30.300
Gabor Szabo: proved it.

119
00:19:30.300 --> 00:19:37.210
Sheena: So, so you can give it a command by typing in a prompt, or speaking in a prompt, but,

120
00:19:37.580 --> 00:19:55.019
Sheena: so I think things have actually been refactored more recently, so commands are just special skills, so you can do something like, forward slash plugin name, colon, command name, and then you can say whatever you need to say. So, for example, I've got a thing called,

121
00:19:55.440 --> 00:19:58.109
Sheena: We'll go through my stuff in a little bit.

122
00:19:58.870 --> 00:20:11.210
Sheena: I'll tell you the first step. So, if I want to build out a big feature on my project, then I'll start off with an idea, and I'll actually make a file called idea.md, and that idea file might have something small in it, like.

123
00:20:11.210 --> 00:20:24.949
Sheena: I want to, like, I'm building this learner management system thing. It's like, I want a way for educators to be able to configure deadlines on… on courses, and it's like, okay, cool. That's, like, a little tiny sentence.

124
00:20:24.950 --> 00:20:33.279
Sheena: And then I've got a command that I'll call on an idea to say, like, okay, we'll, like, do some research and figure out how other people are doing it.

125
00:20:33.280 --> 00:20:50.170
Sheena: And, ask me a bunch of questions about my implementation, and then come up with a formal specification. And this is, like, a chunky workflow, and I don't want to have to type that out every single time. And I come up with a lot of ideas that I want to implement. So I make an idea file, and then I just say, like, cool, make me a spec.

126
00:20:50.270 --> 00:20:57.829
Sheena: And then it'll go through that whole thing where it, like, does the research, it asks me questions, and it comes up with a specification based on all of that.

127
00:20:58.650 --> 00:20:59.420
Sheena: Hmm.

128
00:20:59.420 --> 00:21:05.769
Gabor Szabo: So there's a comment, actually, saying that it's a user-invocable skill, as opposed to the model-invocable skill.

129
00:21:05.770 --> 00:21:14.330
Sheena: Yeah, and you can make it that a skill is both user invocable and model invocable. There's, like, a setting that you can set per skill, and it's just in the markdown front matter.

130
00:21:14.330 --> 00:21:17.310
Gabor Szabo: Okay, and so that's a feature in Clode, right? That's…

131
00:21:17.370 --> 00:21:18.780
Sheena: Yeah, yeah, yeah.

132
00:21:18.780 --> 00:21:24.050
Gabor Szabo: Probably the only AI I'm not using. I'm using all the other ones.

133
00:21:24.050 --> 00:21:33.219
Sheena: I… So, the plugin, directory structure is something that's, quite… it's used all over the place.

134
00:21:33.220 --> 00:21:49.239
Sheena: So the way these things are organized is the same. Different tools will have different, bells and whistles and functionality, but the general structure is the same. So, in Claude, a command is a skill. It's just one that you call yourself.

135
00:21:49.240 --> 00:21:52.689
Sheena: A command might be, like, a separate thing in other…

136
00:21:53.100 --> 00:21:57.390
Sheena: in other setups. What are you using, just out of interest?

137
00:21:57.390 --> 00:22:08.910
Gabor Szabo: I'm using anti-gravity a lot these days, and yeah, and there are some… sometimes I use Copilot, Yeah.

138
00:22:09.970 --> 00:22:22.240
Sheena: All right, no, that's cool. I think, like, look at, look at how plugins are… are set up in that, and have a lot of the same, yeah,

139
00:22:22.240 --> 00:22:30.069
Gabor Szabo: And, sorry, and one more question here, actually, so it's not here. Are you going to show the examples of this? Are you planning to… Yeah, yeah.

140
00:22:30.070 --> 00:22:32.950
Sheena: Well, I can, yeah, yeah. I can show you some stuff that's in progress.

141
00:22:32.950 --> 00:22:34.039
Gabor Szabo: Yeah, excellent, thanks.

142
00:22:34.560 --> 00:22:42.590
Sheena: Awesome. Sweet. Yeah. Okay, any, any other questions? Because I know I went through quite a lot, and it is a little bit,

143
00:22:43.350 --> 00:22:47.810
Sheena: Theoretical still, but maybe it'll make more…

144
00:22:47.810 --> 00:22:50.810
Gabor Szabo: Well, it's excellent, it's just, it's just,

145
00:22:50.940 --> 00:22:57.610
Gabor Szabo: You're going through it very fast, and I have to… I personally have to really concentrate to follow it.

146
00:22:57.610 --> 00:22:59.040
Sheena: Okay, okay. Which is good.

147
00:22:59.430 --> 00:23:01.240
Sheena: Oh, yeah, go for it.

148
00:23:01.240 --> 00:23:14.850
Jan: So, maybe not a question, but one thing I already really like, kind of an aha moment I had, just now, was that, when you talked about using AI on a greenfield project.

149
00:23:15.280 --> 00:23:17.380
Jan: And then,

150
00:23:17.680 --> 00:23:37.389
Jan: talking about the technical depth that it can accumulate, because it is kind of counterintuitive, because you would think that, oh, I'm using AI, so later on I can take care of technical depth using AI, but of course, it doesn't work out, because it does work with the code you have.

151
00:23:37.570 --> 00:23:42.180
Jan: And then even worse, if you don't… if you are out of touch with that.

152
00:23:42.380 --> 00:23:46.490
Jan: Then you cannot even guide it anymore. Yeah, I really like that.

153
00:23:47.120 --> 00:24:05.589
Sheena: Yeah, it's… it took me a few mistakes to figure that out, so like, oh, this is what's happening. And as you work with it more and try to make sure that you can stay in touch with the code enough, then you'll find certain patterns that it tends… or certain traps it tends to fall into.

154
00:24:05.590 --> 00:24:16.439
Sheena: So one of the things I really like about Django is that it's got apps, and so it's got a natural way of separating code up into different pieces that are responsible for different things.

155
00:24:16.440 --> 00:24:32.119
Sheena: So, like, in my LMS, I'll have, like, a specific app for managing deadlines, and it has everything in it, from the models, the database models, the URLs that are involved, the views that are involved, and all of that. And I'll have, like, another app for, like.

156
00:24:32.120 --> 00:24:37.059
Sheena: I don't know, communication preferences, and another app for, like, chat.

157
00:24:37.060 --> 00:24:40.639
Sheena: And the fact that these are separate.

158
00:24:40.750 --> 00:24:58.160
Sheena: means I can keep them separate, and I can maintain boundaries between them, and say, like, cool, this thing can depend on those, this thing can depend on those. This thing's like a base thing that other things depend on, but it doesn't depend on anything. And if you keep track of, like, how things interconnect, and just, like, really keep a handle on that, then…

159
00:24:58.240 --> 00:25:11.200
Sheena: a certain class of debt just goes away. And you can, like, you don't necessarily need to have, like, a firm grasp of all of the nitty-gritty pieces inside an app.

160
00:25:11.290 --> 00:25:27.800
Sheena: But if you know basically what it does, and you're happy with the data structure and the dependencies, then it makes it much easier to just, like, jump in and quickly understand. Yeah, so it's… yeah, it's been a… it's been interesting discovering… discovering things like that.

161
00:25:27.900 --> 00:25:30.040
Sheena: Yeah, so,

162
00:25:30.410 --> 00:25:37.319
Sheena: there's a general recipe that I followed in order to come up with the techniques that I am using now, and…

163
00:25:39.030 --> 00:25:40.460
Sheena: I'm gonna go through that.

164
00:25:40.620 --> 00:25:49.020
Sheena: So, we spoke… we spoke a bunch about, like, trust and maintainability and whatnot. You need to figure out

165
00:25:49.130 --> 00:26:05.220
Sheena: what your level is and what you're comfortable with. It is kind of like working with a team of developers where you can't sit inside their brains and micromanage them at every point of the way. Like, you need to figure out how to build trust into the system.

166
00:26:05.880 --> 00:26:16.200
Sheena: And then, the next thing you need to do, or the next thing I did, maybe you'll do it a different way, is figure out how to get really small things right, for your definition of the word right.

167
00:26:16.980 --> 00:26:31.589
Sheena: Then, you want to try and figure out how to get bigger things right, and then get those big things right as efficiently as possible. And there's, like, each of these things has, like, quite a rabbit hole that you can go down. There's a… there's a lot of different pieces to it. So…

168
00:26:31.590 --> 00:26:41.439
Sheena: a lot of the folks here, I think, are coding with AI in a way that it's like, you… you're like, cool, pull in this function, and some autocomplete stuff.

169
00:26:41.500 --> 00:26:48.490
Sheena: And maybe you have some bigger plans that you get it to implement and whatnot, but it's still… it's, like, very interactive, am I right?

170
00:26:48.780 --> 00:27:01.980
Sheena: Okay, cool, cool. Yeah, so as you go through those interactions, you'll find yourself correcting the AI a whole lot, and saying, like, no, not like that, like this, put this over there, put this over there, and…

171
00:27:01.990 --> 00:27:17.210
Sheena: if you're working in a chat, you'll notice that it gets kind of dumber and dumber as you keep going, because the context just fills up, and now it's all confused and weird. So, on getting small things right, it's almost about, like, optimizing that conversation.

172
00:27:17.380 --> 00:27:27.179
Sheena: So, how do you get small things right? You're working interactively, you're sort of, like, taking the robot by the hand, and you're like, hey, robot, let's work on this now.

173
00:27:27.340 --> 00:27:40.369
Sheena: I think about smaller tasks and smaller instructions, maybe you use, like, a plan mode or something like that. But while you're doing this, I would say a really good focus to have is to reduce the number of corrections needed.

174
00:27:40.370 --> 00:27:48.690
Sheena: So, either by building in different types of validation, so, like, making your tests better, or by reducing the chance of it

175
00:27:48.710 --> 00:27:56.550
Sheena: making mistakes in the first place. So, keeping your skills polished and, keeping your context small.

176
00:27:56.710 --> 00:27:57.600
Sheena: So…

177
00:27:58.240 --> 00:28:11.280
Sheena: You can use better models, of course. Like, you can't just say, like, okay, cool, Opus is messing up, let me just use Fable. And that gets expensive. For me, validation seems to be a much better way of doing things.

178
00:28:11.570 --> 00:28:20.049
Sheena: So, yeah, you can… you can use some perfectly normal guardrails. You can work on making sure that your context is good by default.

179
00:28:20.500 --> 00:28:31.219
Sheena: You want to keep it as small as possible, you don't want to auto-generate your… your ClaudeMD or Agent's MD file, because it's typically…

180
00:28:31.460 --> 00:28:35.449
Sheena: like, it doesn't… it doesn't add what you need.

181
00:28:36.590 --> 00:28:40.109
Sheena: But most of all, you want… you want scaffolding, so that things end up

182
00:28:40.270 --> 00:28:45.740
Sheena: in a good place on the first try. So again, well-written code.

183
00:28:47.300 --> 00:28:55.059
Sheena: sometimes you want to put more content in there. Okay, so one thing that people get wrong, like, one big anti-pattern is…

184
00:28:55.310 --> 00:29:05.319
Sheena: misusing the context. So, like, when you're talking to your agent, you start a conversation, and… That conversation,

185
00:29:05.510 --> 00:29:23.699
Sheena: gets filled up with context. So when you start off, there's, like, a system prompt, there's some tool definitions, and things like that, and that's in the context window. And then your Agent or CloudMD file also gets loaded into the context, and then you'll say something. You'll say, like, hey, fix this, and then the…

186
00:29:23.760 --> 00:29:35.820
Sheena: Agent… it'll read a bunch of files, it'll think about things, it'll do some reasoning, it'll respond, it'll call some tests, it'll, like, write some code, and then you have…

187
00:29:35.820 --> 00:29:45.269
Sheena: and then I did something wrong, so you correct it, and then your agent responds… responds, and then there's more back and forth, and more back and forth, and more back and forth, and it…

188
00:29:45.270 --> 00:30:01.630
Sheena: like, it ends up being kind of confusing, because a lot of the stuff that's in this context window is like, no, not that way, do it this way. No, not that way, do it this way. No, not that way, do it this way. And every single time you send a message off to the… off to the model, you're sending this whole window across.

189
00:30:01.730 --> 00:30:18.720
Sheena: And so, this whole window is a confusing thing to read. Like, imagine giving instructions to a junior developer, where you're like, okay, do this, not like this, not like this, do this, not like this, and it's just this weird flowing conversation, and now they're just supposed to do the right thing with this, like, chunk of information.

190
00:30:18.720 --> 00:30:28.480
Sheena: So, what you really want to do is try to keep your context small. Like, at some point, like, even if you have a really, really big context window and it's allowed.

191
00:30:28.480 --> 00:30:36.280
Sheena: Equality starts to drop as you fill it up, because you tend to have more, like, confusing, contradicting information in there.

192
00:30:36.320 --> 00:30:37.470
Sheena: And so…

193
00:30:38.980 --> 00:30:51.179
Sheena: If you don't manually clear your context, then it fills up, and then eventually gets compacted, and now all of that weird noise is still in context, it's just, like, compressed, and it's compressed in a way that, like.

194
00:30:51.370 --> 00:31:07.639
Sheena: the AI was like, cool, I think this is important, let's keep that part, I don't think that part's important, let's not keep that. And, like, they are getting… they are learning to do better jobs, which is fantastic, but it is still very… it's lossy. So…

195
00:31:07.880 --> 00:31:18.619
Sheena: what I recommend up front is… is clear the context really often. So you do a thing, then you clear the context, then you do the next thing, then you clear the context. And that keeps things very, very small.

196
00:31:18.780 --> 00:31:35.819
Sheena: But it does mean that, like, if during this conversation you were adding useful information about, like, how you like to write code, that's not going to be available anymore if you're clearing the context all the time, and that's why you'd start to embed this stuff into skills. So…

197
00:31:35.880 --> 00:31:42.909
Sheena: yeah, clear it often, and make sure that the correct information is available for new conversations.

198
00:31:43.620 --> 00:32:03.469
Sheena: So, for example, if you're holding a full-stack app, like I am, you would want to have certain context in play if you're writing front-end code versus back-end code versus database code, authentication code, admin code. Like, you need the model to know about different things when it's doing these different things, and so…

199
00:32:03.550 --> 00:32:07.659
Sheena: Yeah, that is… that is where skills come in, so that's progressive disclosure.

200
00:32:07.940 --> 00:32:26.399
Sheena: So, you load… so here's an example of how you might organize your skills inside, like, if you're using Claude, it would be like this. If you're using a different thing, it would be very similar. You basically have a skills directory, and then you have a name, and then you have a skill.md file, and the skill.md file just explains

201
00:32:26.400 --> 00:32:28.819
Sheena: The stuff that you would usually give in feedback.

202
00:32:28.820 --> 00:32:30.130
Sheena: To the agent.

203
00:32:30.230 --> 00:32:33.480
Sheena: Alright, so…

204
00:32:33.970 --> 00:32:53.940
Sheena: So as you're polishing this stuff, you'll be working interactively. And you'll notice, like, okay, cool, I put a bunch of work into my testing skill, and it got it wrong. And now I'm going to refine my testing skill and try again. Oh, it still got it wrong, but less wrong. And you'll go through this loop where you polish it, and polish it, and polish it.

205
00:32:53.940 --> 00:32:54.990
Sheena: and…

206
00:32:55.060 --> 00:33:09.880
Sheena: eventually, you're spending more time on Markdown than on writing code, and that can feel, like, frustrating. It could feel like you're a little bit lost, maybe. Am I doing the right thing? It can give you all sorts of feelings.

207
00:33:09.960 --> 00:33:21.949
Sheena: And it can feel a lot like you're chasing diminishing returns, and I would encourage people, typically, to chase those diminishing returns. So, if you…

208
00:33:22.010 --> 00:33:40.260
Sheena: So… so we, as… as software people, we know that every big problem is just a combination of small problems, right? Like, you have something big and scary to solve, you break it down, break it down, break it down, and then eventually you've broken it down small enough that it's like, oh, that's… that's clear, that's clear, that's clear, and you just, like, knock off these smaller tasks.

209
00:33:40.310 --> 00:33:48.480
Sheena: It's the same with an AI, like, if you make it more able to succeed on the smaller tasks.

210
00:33:48.650 --> 00:34:01.970
Sheena: then it is more able to succeed on longer chains of tasks, and so it can do bigger tasks. So it just increases the chance of success on larger pieces of work if you spend some time polishing the small things. So…

211
00:34:02.170 --> 00:34:09.649
Sheena: As an example, let's say we've got 10 coins that we're flipping, and we have a 50-50 chance of success on any

212
00:34:09.790 --> 00:34:28.089
Sheena: of these coins, so we might win, we might lose. If we increase our chance of success by, like, one, then it's like, okay, cool, maybe sometimes one of our chain links doubles, maybe we get a really long one, maybe we get a really, really long one. If we… so, like, just, like, increasing the chain link

213
00:34:28.090 --> 00:34:42.160
Sheena: the… the probability of success slightly, you can get, quite significant gains on… on longer things. I encourage you to write a little simulator as homework, where you're like, okay, cool, let's… let's have this many,

214
00:34:42.159 --> 00:34:54.210
Sheena: coins, and let's flip them all 100 times, and change the percentage of success, and you'll see how the chain links, like, get radically longer. It's like, okay, cool, we can get bigger things done.

215
00:34:54.530 --> 00:34:56.139
Sheena: Alright, so…

216
00:34:56.739 --> 00:35:05.790
Sheena: as you do this, you'll get to a point where you're like, okay, cool, now the code is typically, like, up to scratch, and up to my standard. How do I…

217
00:35:05.790 --> 00:35:18.020
Sheena: do bigger things now, because now it's, like, you're not as required in the process. You can say, implement this function, and then it just does it, and it's like, sweet, cool, it worked, and it worked to my standard, and what is my job now?

218
00:35:18.020 --> 00:35:22.890
Sheena: now you can start thinking about getting bigger things right. Yeah, I see a question.

219
00:35:25.760 --> 00:35:32.109
Gabor Szabo: Yeah, there's a question in the chat. What are examples of these small improvements?

220
00:35:32.480 --> 00:35:45.989
Sheena: Okay, cool. So, the small improvements would typically be improvements to your skills. So, my skills have gotten a little bit big, but basically, let's say you're using,

221
00:35:47.300 --> 00:35:52.509
Sheena: Let's say you're… you're using PyTest, right, to write your tests.

222
00:35:52.620 --> 00:35:55.570
Sheena: And you find that…

223
00:35:56.000 --> 00:36:12.320
Sheena: whenever you ask, your… the AI to make a change to configuration, then it writes a test against that configuration, so it must be configured exactly like this, and it's like, wow, no, no, configuration is meant to change, and so we shouldn't expect

224
00:36:12.320 --> 00:36:29.339
Sheena: the configuration to only have one value. So don't test against that. And there's stuff like that where it just, like, makes tests, like, far too rigid, and so it just ends up being, like, weird and brittle in the way. And so you'll… you'll then go back to your testing skill and say, like, okay, cool.

225
00:36:29.370 --> 00:36:39.270
Sheena: these tests are bad practice for this reason, don't do that, do this instead. So that would be an example, where you just, where you make, like, slight tweaks in behavior.

226
00:36:39.290 --> 00:36:50.570
Sheena: So, another way to think about it, like, let's say you're working on a team of developers, and there's somebody new on the team, and they, write some code, and you review the code, and you see, like.

227
00:36:50.770 --> 00:37:08.390
Sheena: they did, like, 5 things that you're like, mmm, this isn't mergable right now, because, we don't do that. This is, like, not compatible with this future thing that we want to do, and you'll give them feedback, right? And that feedback is something that you sort of, like.

228
00:37:08.510 --> 00:37:20.809
Sheena: feed into their brain almost by coincidence. It's like, if they stumble on a problem, then you'll… you'll give them some information about not making that mistake again.

229
00:37:21.260 --> 00:37:25.479
Sheena: And it's… it's like this slow process.

230
00:37:25.540 --> 00:37:40.289
Sheena: With… when you're doing this with skills, instead of doing it in a conversation, you'd put it into the skill itself, and it's like, here's a guide to follow, and every time you do anything to do with testing, follow this guide, because then…

231
00:37:40.290 --> 00:37:45.639
Sheena: you won't make those mistakes, I won't have to give you the same feedback. Does that kind of make sense, Lilian?

232
00:37:49.140 --> 00:37:53.320
Sheena: Give me thumbs. Okay, cool, cool. Does anybody else have questions?

233
00:37:55.640 --> 00:37:57.170
Sheena: Okay, alright.

234
00:37:57.460 --> 00:38:12.670
Sheena: Yeah, so polish the skills, it's worthwhile. And then you get to a point where you're like, okay, this is… this is good enough, or I… I want to move on to bigger things, or I feel like I'm not using my brain correctly,

235
00:38:12.700 --> 00:38:24.469
Sheena: And then you can start working on bigger things, and when you want to start working on bigger things, it's useful to have a larger process or workflow that you work within. So…

236
00:38:25.460 --> 00:38:36.460
Sheena: how do you get a big thing right? Step one is figuring out what the big thing even is, and then you break the big thing into small things, and then you get the small things right. So…

237
00:38:37.200 --> 00:38:44.549
Sheena: I follow a process that is very much based on spec-driven development. Who here has heard of spec-driven development?

238
00:38:45.790 --> 00:38:54.940
Sheena: Okay, cool. Alright, there's a couple of hands. This is good. So, spec-driven development is a process of developing code where you…

239
00:38:55.190 --> 00:39:00.710
Sheena: have different, like, markdown artifacts over time, and these aren't, like.

240
00:39:00.770 --> 00:39:14.710
Sheena: skill files and things like that. These are, like, descriptions of your project, and what you want to do, and where you're at with it. So I gave you a little bit of a introduction earlier where I said, like, I'll take an idea, and I'll turn it into a specification.

241
00:39:14.710 --> 00:39:33.270
Sheena: So the idea is a file, and the spec is a file, and if I'm doing research, that gets saved as files. And then, when I pick up the next step in this workflow, it'll look at those files, and then it'll say, okay, cool, now that I've got a good specification, I can make a plan on how to implement it, and that is another file.

242
00:39:33.270 --> 00:39:50.319
Sheena: And so, it's almost like you're keeping checkpoints, as specific files through each stage of the workflow. So, you have multiple steps, you have multiple phases, I'll tell you about the ones that I use. You might want to do something different, that's okay, but I do find that it's a…

243
00:39:50.510 --> 00:39:56.849
Sheena: useful way to think about multi-stage workflows in general. Like, I use…

244
00:39:56.980 --> 00:40:12.959
Sheena: I use Claud a lot. I use it for, like, writing code, but I also use it for, like, making social media stuff, and, like, figuring out, yeah, like, content for drones, strangely enough, at the moment, so it's…

245
00:40:12.960 --> 00:40:25.549
Sheena: it's, like, if you are able to, like, take a workflow that is kind of a human thing, and break it down into phases, and make sure each phase goes well, then you can get some really big things done. So…

246
00:40:25.870 --> 00:40:34.849
Sheena: So yeah, you think about multiple phases, and then you make separate commands for, like, executing those phases, and then when a phase executes, it'll either be, like.

247
00:40:35.360 --> 00:40:45.800
Sheena: creates more markdown file, markdown stuff, or maybe it makes… write some code or write some tests. So here is the… the flow that I've got, more or less.

248
00:40:46.050 --> 00:41:03.529
Sheena: this is a bit simplified now, but basically, I start off with an idea. Based on the idea, I'll do a bunch of research, come up with a specification. That's a pretty interactive process, typically, where it'll say, like, oh, is this what you mean? Like, - I meant that. It's like, okay, cool, let me go see how people do that thing.

249
00:41:03.800 --> 00:41:21.349
Sheena: then once the specification is there, I can say, cool, I want to make a plan on how to implement this thing, but I also want to make a plan on how, like, somebody would, like, click test the thing. Like, if I had a QA human being, like, what would they do, what would they see in order to get this right?

250
00:41:21.370 --> 00:41:26.360
Sheena: once the plan is in place, I can code it, and then I can…

251
00:41:26.450 --> 00:41:46.219
Sheena: actually run the QA plan. So sometimes, like, if you… sometimes things are more effectively tested by clicking on things than by asking the agent to test things, because also, like, it won't be able to, like, notice if things in the front end are overlapping, or weird things like that. And so, I'll get it to behave like a human being over there.

252
00:41:46.220 --> 00:41:53.490
Sheena: And then, like, once everything passes, it's like, sweet victory, it worked. And that's how I get, like, most of my big things done. So…

253
00:41:53.490 --> 00:42:00.880
Sheena: I'll tell you a little bit about what I'm building. I'm building this learner management system, So…

254
00:42:00.920 --> 00:42:20.839
Sheena: learner management systems are tools for learner managers, typically. But from the learner's point of view, it's usually content delivery, it's like a clever textbook. And I'm sure many people here have interacted with different types of, like, learner management system things, like even Coursera and Udemy, stuff like that, so you can think of it as a…

255
00:42:20.840 --> 00:42:22.069
Sheena: as an LMS,

256
00:42:22.070 --> 00:42:28.339
Sheena: it's a way of, like, getting… getting information to the… to the learner and, like, tracking their progress.

257
00:42:28.480 --> 00:42:33.300
Sheena: So, I've been thinking about learner management systems for some… for some time, because

258
00:42:34.300 --> 00:42:40.519
Sheena: Like, if you go to an educational institution, and they have a learner management system.

259
00:42:40.630 --> 00:42:44.749
Sheena: the learner managers bought it, not the learners.

260
00:42:45.490 --> 00:42:53.950
Sheena: It's not necessarily optimized for the learners, it's optimized for the people managing them, and so… It's, like, not…

261
00:42:54.330 --> 00:43:03.490
Sheena: like, it's not super flexible, typically. Like, some of them will have, plugins and whatnot that you can add on to make it do different things, but…

262
00:43:03.630 --> 00:43:15.779
Sheena: at its essence, it's, like, a clever textbook with some videos and quizzes. And I think that we can do much, much better if we are actually focused on the learner experience. And so I'm building this LMS

263
00:43:15.890 --> 00:43:20.619
Sheena: I'm gonna go through… actually, yeah. So, like.

264
00:43:20.840 --> 00:43:28.000
Sheena: earlier on, I mentioned that I used to work for this tech boot camp, and we did this learning-to-earning non-profit thing, it was really cool.

265
00:43:28.160 --> 00:43:35.390
Sheena: COVID happened, and that was hard. Like, pre-COVID, all of our people were on-premises. We had about 250 students.

266
00:43:35.390 --> 00:43:48.820
Sheena: And we needed to go remote very quickly. And so I was like, okay, cool, we need an LMS, and I looked around, and I tried to find something, and found all these clever textbooks, and, like, some of them were free, some of them were very expensive, but they were all just clever textbooks.

267
00:43:49.010 --> 00:44:05.119
Sheena: And I was like, okay, what we want to do here is train professional developers. How do you make a professional? You take a person and you treat them like a professional, and then they become a professional. That seems to be the way to do it. And so, like, okay, how do we… how do professional devs work?

268
00:44:05.120 --> 00:44:18.829
Sheena: Usually there'll be some kind of project management tool, like a Kanban board, something like that. Maybe they would have to make pull requests and review each other's code and things like that.

269
00:44:19.180 --> 00:44:29.130
Sheena: there are a lot of LMSs out there that have, like, GitHub integration, but it's just like a plugin. It's clearly an afterthought. It's not, like, built into how you teach. And so we ended up building our own thing.

270
00:44:29.140 --> 00:44:34.140
Sheena: And it… it worked, it worked really well.

271
00:44:34.140 --> 00:44:36.210
Sheena: For us, it sucked for other people.

272
00:44:36.210 --> 00:44:58.000
Sheena: So for us, like, a bunch of people… like, it was working really, really well for us, and then other people wanted to use it. They were like, can we use this to teach copywriting? We're like, no, no, it's not for that. And they tried anyway, then they were like, this sucks. We're like, I know, it's not for you, it's for software. Your copywriters shouldn't have to make pull requests.

273
00:44:58.000 --> 00:44:59.860
Sheena: So…

274
00:45:00.580 --> 00:45:24.010
Sheena: So that's why I'm building something new. So it's, like, some things in an LMS are just standard, some things need to be configurable, or skiddable, or extendable, and some things just need to be, like, completely throwawayable. Like, you should be able to take some things out and just say, like, we don't need that, put something else in. And that's also, like, why I'm using Django, because the app system is just so freaking wonderful for building something that's modular.

275
00:45:24.070 --> 00:45:33.489
Sheena: So… Here's an example, of how I'm using Spectriven development within that thing. So I went…

276
00:45:33.820 --> 00:45:51.380
Sheena: students and educators to be able to talk to each other through a messaging system. And so I'm like, alright, we need educators to talk to learners. Sometimes we'll need learners to talk to other learners. We'll need things to be configurable. So I'll start off with an idea and just say, like, hey, we need this chat thing.

277
00:45:51.520 --> 00:45:58.909
Sheena: And then I run this command called spec from idea. And what does that do? It'll start off by doing some research.

278
00:45:58.910 --> 00:46:16.930
Sheena: One of the nice things about working on an LMS is that there are so many out there already that I can go and look at what other people have implemented, I can go and look at the forums and say, like, okay, cool, people really don't like that, they do like that, that tends to be brittle, this is something people ask for a lot. Now, if I was to do that work myself.

279
00:46:16.970 --> 00:46:25.030
Sheena: it would be a lot of work, it would be a lot of, like, scrolling and finding, but I can just say, hey, robot, go and do this research for me. What do people want?

280
00:46:25.070 --> 00:46:30.260
Sheena: And they'll come back and they'll say, this seems like a good idea, and I'll be like, okay, cool.

281
00:46:30.260 --> 00:46:48.590
Sheena: that's… that's great, let's… let's build that. So it'll capture its research and markdown files, so it can refer to it, and I can refer to it, and then it'll use parallel sub-agents and whatnot, just to keep context clear, because if you do everything in one thread, as we've… we've spoken about, it gets kind of messy, so…

282
00:46:48.890 --> 00:46:56.320
Sheena: yeah, at this point, I'll start using things like parallel sub-agents, primarily in order to keep context clear.

283
00:46:57.230 --> 00:47:11.540
Sheena: And then, eventually, it'll ask me a bunch of questions and come up with a thing called a spec, and that spec explains the decisions that were made, it explains the success… the success criteria, and

284
00:47:11.750 --> 00:47:19.529
Sheena: format-wise, it's nothing fancy. Like, I just need to read through it and make sure I'm happy. Now, one thing that's quite interesting here is that

285
00:47:19.610 --> 00:47:36.220
Sheena: a lot of people, when they're building out spec… oh, I saw Gabor had a question, and LMS, like Moodle. Yes, yes, like Moodle. I've heard many… like, Moodle did some really good things for the industry. I… like, they're very impressive, but it's…

286
00:47:36.680 --> 00:47:48.559
Sheena: I've never met a learner who appreciates it. I've only met learner managers who do, and I think that that's a big miss, that maybe I just haven't met those learners. Yeah, but anyway,

287
00:47:49.540 --> 00:48:03.449
Sheena: so something that I've found, in this process that is quite important is that I need to manage my own attention in a way. Like, if I write… if I get it to write out these, like, super heavy, spec documents.

288
00:48:03.630 --> 00:48:16.600
Sheena: that I now need to read and verify myself. If it's not set up in a way that I can pay attention the whole way through without, like, falling off my chair, then it's not working, because I need to spot the problems as early as I can.

289
00:48:16.620 --> 00:48:25.859
Sheena: So I really optimize for readability and my own attention, more than writing the perfect, ultimate spec.

290
00:48:26.040 --> 00:48:38.289
Sheena: I think, like, through all of this, like, finding ways to make sure that your attention is managed and used on the right things is really, really important, because otherwise, it's easy to just get lost in the stuff. All right,

291
00:48:38.450 --> 00:48:39.570
Sheena: Nope.

292
00:48:40.010 --> 00:48:47.579
Sheena: When the robot comes up with a spec, it'll probably have all sorts of cool ideas about things that

293
00:48:47.580 --> 00:49:09.380
Sheena: that it might want to implement, like, oh, maybe we should make this real-time immediately, and maybe we should do this, and maybe we should have some kind of moderation feature, and, and it's like, okay, cool, do we need that? Scope creep seems like it would be free, because it's the agent building it, not you, and so you can just be like, sweet, that sounds like a fun thing, let's build that, but it's not free.

294
00:49:09.380 --> 00:49:28.849
Sheena: Because integration matters. Because, like, let's say you're working on a bunch of specs at the same time, and all of them have scope creep, now you'll get to a point where you're just, like, sitting and trying to integrate your scope creep so that you can move on to the next thing. And so, it is still important to keep a handle on that. So a lot of the, like, old best practices around just

295
00:49:28.850 --> 00:49:32.239
Sheena: Like, the mental disciplines that you need to have around, like.

296
00:49:32.480 --> 00:49:38.240
Sheena: like, where should you show restraint? That still comes into play with these tools. And so.

297
00:49:38.380 --> 00:49:56.319
Sheena: something that I'll often do in a spec, if it comes up with something scope creepy, I'll say, like, that's a great idea, let's put that in a different spec, and I'll get to it later, maybe, if there's space for it. And so you can, like, break these things down and interact with it on that level. Yeah, again, optimize for your attention.

298
00:49:57.290 --> 00:50:03.650
Sheena: once the spec is in a good place, then I'll say, alright, I want to make a plan from the spec. So…

299
00:50:04.920 --> 00:50:10.149
Sheena: if… so I'm working on something that's very front-end heavy, it has,

300
00:50:10.150 --> 00:50:31.510
Sheena: like, the learner experience is critical, because, like, it just is. Like, they are the primary user, really, and so it needs to be, like, very bug-free for them, and it needs to look good and be polished. And so, I'll, like, if there is any kind of front-end change, or anything that could affect the front end, then I'll say, like, okay, make a QA plan.

301
00:50:31.530 --> 00:50:35.139
Sheena: And the QA plan is a way to, like.

302
00:50:35.300 --> 00:50:45.830
Sheena: literally just click through the process and say, like, okay, if I click on this button, fill this in over there, then I expect that over there, and it's something that a human would be able to follow who is non-technical.

303
00:50:45.940 --> 00:50:51.499
Sheena: And… there's a… there's a reason for that. Because if I…

304
00:50:51.810 --> 00:51:00.019
Sheena: if I rely entirely on tests, it'll miss a bunch of things, because it's not… like, there are some, just, like, front-end interaction things that aren't…

305
00:51:00.190 --> 00:51:07.579
Sheena: like, it's just not obvious how to test them. It's like, is the thingy overlapping the other thingy? Like, you don't know until you've looked.

306
00:51:08.590 --> 00:51:17.590
Sheena: it doesn't behave the same on different browsers. Like, you can test it up to an extent, but, like, sometimes it's just not immediately clear that something broke the CSS.

307
00:51:18.910 --> 00:51:20.770
Sheena: Right, then…

308
00:51:20.880 --> 00:51:36.000
Sheena: I'll also make a plan around the actual code changes. So, when you plan out, like, a significant feature, like messaging, for example, then there's all these different pieces to the puzzle. There's, like, okay, what's the database? What does that look like?

309
00:51:36.000 --> 00:51:46.499
Sheena: Alright, there'll be some views, there'll be some permissions, there'll be some front-end stuff for the educator, there'll be some front-end stuff for the learner, there'll be some stuff that kind of overlaps.

310
00:51:46.500 --> 00:51:52.660
Sheena: There's going to be rules about who can message who, how do you discover that, and so there's all these, like.

311
00:51:52.960 --> 00:52:00.449
Sheena: Pieces of the puzzle, and… I'm sure you've seen this before, like, when you were all baby devs.

312
00:52:00.470 --> 00:52:16.549
Sheena: Where you'd start building out a feature, you'd be like, okay, I'm gonna come up with the perfect data structures, and then you'll do that, and be like, okay, now I'm gonna come up with the perfect views, I'm gonna come up with the perfect permission system, and you think about, like, doing it in these, like, horizontal layers, almost.

313
00:52:16.550 --> 00:52:20.729
Sheena: And that's, like, a normal thing, because it just fits in people's brains really well.

314
00:52:20.730 --> 00:52:30.849
Sheena: But, it tends to lead to scope creep, because you'll, like, over-design the data structures, and by the time you're building out the front end, you'll be like, oh, I forgot about this thing, you know, everything's a bit of a weird mess.

315
00:52:30.850 --> 00:52:35.250
Sheena: And so, what you really want to do is try to think about things in narrow, vertical slices.

316
00:52:35.250 --> 00:52:53.409
Sheena: So it's like, okay, what if somebody has a message already? Where would they see it? It's like, okay, we need a message model, we need a view for a person to see their own messages, and, like, we need some templates around that. Great. Okay, now we need a way for them to send a message. How do we do that? Oh, we need some permission stuff, we need some front-end stuff. So you think about these vertical spices.

317
00:52:53.410 --> 00:53:02.420
Sheena: And do the same with the AI as well. Tell it to, like, plan stuff out in vertical slices, because it'll do a much better job with much less, like, weird scope creep and rework.

318
00:53:03.160 --> 00:53:05.670
Sheena: Then…

319
00:53:06.400 --> 00:53:12.600
Sheena: one thing that I've noticed as well, like, it might have been… it might be better now, but something that I've noticed is that, like.

320
00:53:13.030 --> 00:53:17.180
Sheena: Sometimes you'll have a… a bunch of skills, And…

321
00:53:17.220 --> 00:53:34.980
Sheena: you'll tell your LLM, do this thing, and it'll be like, I know how to do that, and I'll just go do it without necessarily looking at your skills. And so, whenever I make a plan, I'll… part of the planning process will be to say, like, okay, which skills come into play here? Because I want to make sure that they actually get used, and you don't just rely on memory.

322
00:53:34.980 --> 00:53:37.959
Sheena: Because otherwise, it'll just rely on pre-training sometimes.

323
00:53:39.190 --> 00:53:40.360
Sheena: Then…

324
00:53:40.620 --> 00:53:58.669
Sheena: I will review this plan, but obviously at this point, often the review is very, very brief. It'll be mostly structural and making sure that the right things are happening in the right places, and it is, in fact, following instructions and mentioning the right skills. Like, as I have made the,

325
00:53:58.900 --> 00:54:03.859
Sheena: plan from spec skill, command itself better, and the specs itself better, like.

326
00:54:04.040 --> 00:54:09.159
Sheena: further steps need less and less review. Like, you want to catch problems early?

327
00:54:10.330 --> 00:54:12.439
Sheena: Alright, any questions on this stuff?

328
00:54:16.080 --> 00:54:17.070
Sheena: Okay.

329
00:54:17.700 --> 00:54:18.520
Sheena: Sweet.

330
00:54:18.720 --> 00:54:19.680
Sheena: Then…

331
00:54:19.860 --> 00:54:36.950
Sheena: Next thing I do is implement the plan, with another command. So, this again will… it'll go through all of those, those vertical slices, and separate everything out into batches, and execute those using sub-agents. And those sub-agents

332
00:54:37.200 --> 00:54:40.910
Sheena: Like, it's… it is, again, partially…

333
00:54:41.310 --> 00:55:00.230
Sheena: there in order to protect context, because you don't necessarily want to load the whole context into the context window every single time. You'll just be like, okay, cool, let's make sure that the speech bubble shows up in the right place and it's stored in the database, great. Okay, throw away the context. Let's do this next bit, great, throw away the context. It should be able to ramp up its own context when it needs to.

334
00:55:00.420 --> 00:55:13.619
Sheena: So that happens in parallel, when it can, but really the point is, again, to protect the context. And then the other thing that's important is to have a separate agent for code review. You, like.

335
00:55:14.130 --> 00:55:24.159
Sheena: by default, if you ask an LLM to write some code, it'll try to do a good job, but it focuses on one thing. Get something else to review its work.

336
00:55:25.200 --> 00:55:38.029
Sheena: Then, if there is a QA process, I'll ask it to make… I'll ask it to run that, and it will make a report. So, it'll make use of Playwright. Who here has used Playwright?

337
00:55:38.790 --> 00:55:40.130
Sheena: That's so nice.

338
00:55:40.390 --> 00:55:42.379
Sheena: Who's used Selenium?

339
00:55:43.680 --> 00:55:51.969
Sheena: Selenium? Yeah, it's yeah, so I started off with Selenium a long time ago. Playwright is so much nicer, it's just…

340
00:55:52.790 --> 00:55:58.400
Sheena: Easier to use, and it's more built for testing, so it has…

341
00:55:58.510 --> 00:56:09.590
Sheena: different kinds of things built in that make it easier. So I use PlayerArtMCT for this doQA thing, but when I want to do any kind of, like, integration tests, then I'll use it in the test suite itself.

342
00:56:11.060 --> 00:56:30.489
Sheena: So with the QA, it'll explain, like, okay, cool, I want you to follow this flow, I want you to click here, go there, click there, expect this message, and it'll execute that flow on multiple screen sizes. So it'll say, like, okay, does it work on a big screen? Does it work on a phone? Does it work on this? And it'll point out, like, where things go wrong. It'll take a bunch of screenshots.

343
00:56:30.490 --> 00:56:34.140
Sheena: And it'll generate a report. So…

344
00:56:34.170 --> 00:56:41.210
Sheena: Let me actually show you one, because I think we're getting… With me.

345
00:56:44.680 --> 00:56:49.050
Sheena: Give me just one second, and I'll find you one that I can show you.

346
00:57:05.830 --> 00:57:12.690
Sheena: Okay… Here you go, I found one… Okay, so…

347
00:57:17.260 --> 00:57:19.419
Sheena: Oops, let me close out.

348
00:57:20.030 --> 00:57:38.520
Sheena: Okay, so this is an example of a QA report. So it'll have a bunch of tests, and it'll come up with screenshots, which I can zoom in on. They'll say, like, okay, this is… this is what I've actually implemented. If it… it'll… it'll check the layout on different screen sizes and whatnot. This

349
00:57:38.640 --> 00:57:39.610
Sheena: as a…

350
00:57:39.950 --> 00:57:49.670
Sheena: as a document is pretty difficult to review, so what I'll usually actually do is just look at the screenshots directly, and say, like, okay, how… how do these things work?

351
00:57:50.320 --> 00:57:55.780
Sheena: And I'll go through it and be like, yeah, that's what I meant, that's what I meant.

352
00:57:56.180 --> 00:57:57.639
Sheena: And that kind of thing.

353
00:57:57.920 --> 00:58:09.229
Sheena: And I can see, like, okay, how it works on the different screen sizes and things like that. So this won't catch the actual, like, interaction and scrolling and stuff like that, but typically what happens is

354
00:58:09.370 --> 00:58:14.910
Sheena: once the QA is run, like, my QA command has, like, a few steps to it,

355
00:58:15.080 --> 00:58:23.239
Sheena: It'll run through it, but then it'll also say, oh, if you spot any bugs, if you spot anything that isn't meant to be as it is, then,

356
00:58:23.690 --> 00:58:43.150
Sheena: like, there is a mechanism for… for fixing bugs, and if the bug has, like, an obvious fix, then there's, like, another agent that'll fix it quickly, and then it can take another screenshot, or if it is something where it needs my decision, it'll add it to, like, an inbox for me, where I need to go through and be like, okay, cool, this is my decision, this is my decision. So…

357
00:58:43.200 --> 00:58:44.409
Sheena: That is that.

358
00:58:44.620 --> 00:58:47.500
Sheena: And then there's a human review.

359
00:58:48.120 --> 00:58:50.590
Sheena: So, any, any questions up until here?

360
00:58:52.410 --> 00:58:55.300
Sheena: Okay. So, like, one thing to know is that

361
00:58:55.700 --> 00:59:08.130
Sheena: going through this process, initially it is… I did just do it all with markdown files. Like, now my process is a bit higher level, where I've got different tools for orchestrating things, but…

362
00:59:08.130 --> 00:59:19.050
Sheena: like, starting off with just, like, markdown files, and outputting more Markdown files, that is a very solid way to do things. And as you do this, like.

363
00:59:19.620 --> 00:59:28.629
Sheena: my approach works for me, and it works for my brain, and the projects that I'm working on. Your projects will likely be different, and so…

364
00:59:29.020 --> 00:59:48.889
Sheena: a general thing that I like to recommend is, like, don't just copy somebody's approach entirely. Take the pieces that work for you, and look at other approaches that exist on the internet, and adapt them for your workflow, and do it piece by piece, and play with it.

365
00:59:49.210 --> 01:00:01.279
Sheena: like, instead of writing the code directly, we're writing the machine that writes the code, and so a lot of the same kind of engineering practices come into play that's just very different. Like, there's a lot of overlap, but it's…

366
01:00:02.090 --> 01:00:06.070
Sheena: Yeah, it's… it's a journey. Alright, so…

367
01:00:06.290 --> 01:00:16.770
Sheena: once the code has been written, and the QA has been run, then me, the human, I will review. I usually just have, like, a little fewer… oh, I see a question.

368
01:00:18.170 --> 01:00:28.350
Gabor Szabo: Yeah, in the chat, there is a question. Correct. How much of the generated code do you read, and at what point during the process?

369
01:00:28.840 --> 01:00:48.150
Sheena: That's a good question. So I start reading it at this point, so I'll say, like, implement the whole thing, and then I will… and then I'll start to review it. So, I have this little thing called, well, it's… it's not mine, it's called Diffit, which I really like, it's just a little diff viewer that's… that you can run, and you…

370
01:00:49.300 --> 01:00:52.439
Sheena: It's sort of like the fewer that you can use.

371
01:00:52.440 --> 01:01:16.140
Sheena: in GitHub or whatever, like, if you make a PR, then you can see the diff it there. So, diff it is just something that you can run on your computer, so you don't need to expect GitHub to be up and running, because I bumped my head on that a few times. So, I'll open that up, and I'll get a list of, like, all of the files that have changed, and I'll be able to go through that in as much detail as I see as necessary.

372
01:01:16.700 --> 01:01:29.659
Sheena: initially, I used to go through a lot of things, now my main focus is on structure more than anything else, more than the nitty-gritty details. So, I'll check, like, earlier on, I was talking about how

373
01:01:29.820 --> 01:01:46.950
Sheena: different, like, certain apps within the project need to depend on certain things, and I'm… I'm very careful about those dependencies, edges in that graph. So I'll review that. I'll review database structures, so, like, how did… like, what did it do to the database? What changes does it want to make?

374
01:01:46.950 --> 01:01:53.090
Sheena: I'll review, like, some front-end stuff, just because I want certain things to be built in a reusable way.

375
01:01:53.090 --> 01:02:08.599
Sheena: So it's more like structure and style and architecture, more than, like, the nitty-gritties of the code. If something is very mission-critical, then I'll review that section in great detail, but most of the time, I find it gets the, like, smaller functions right.

376
01:02:08.600 --> 01:02:10.830
Sheena: Yes.

377
01:02:11.470 --> 01:02:23.399
Sheena: I find, like, the more that I put effort into skills and good review and automated review and, checking on things, then the less I need to read every single line.

378
01:02:23.400 --> 01:02:31.710
Sheena: There are certain files that I just don't even review anymore. I'm just like, oh, it's one of those, it's fine. I don't even need to look at it, it's fine. Yeah.

379
01:02:33.310 --> 01:02:40.219
Sheena: If you want, I can show you what Diffit looks like. I don't know what I've got open at the moment. Let me see, I can open up something.

380
01:02:45.160 --> 01:02:47.600
Sheena: Just one moment,

381
01:02:51.700 --> 01:02:54.450
Sheena: Okay, I'm opening up a random branch.

382
01:02:54.880 --> 01:03:03.589
Sheena: And I'm not really sure what's gonna be in here, but it's just as an illustration. So, here I've got VS Code, I've got this,

383
01:03:03.750 --> 01:03:11.590
Sheena: deadline management… thing that's open, so I can just go like this, and I can say,

384
01:03:11.860 --> 01:03:14.780
Sheena: what was the command? So I've got, like, shortcuts, but I'll use…

385
01:03:15.110 --> 01:03:17.609
Sheena: Command from here, the long cut.

386
01:03:23.370 --> 01:03:24.829
Sheena: Okay, so I'll do this.

387
01:03:27.830 --> 01:03:30.460
Sheena: And now it can be opened up.

388
01:03:30.660 --> 01:03:43.529
Sheena: I can close that, I can close that, and I can zoom in a little bit, because it's a small screen, and now I can… I can go through things as much as I want to, in order to understand. So…

389
01:03:44.210 --> 01:03:51.170
Sheena: Usually, these days, I hardly look at the tests. And this is where I keep all my specs, I don't need to look at that.

390
01:03:51.430 --> 01:04:10.469
Sheena: I'll check if it installed anything new. You're like, okay, cool, pyproject.taml, okay, cool, there's this framework thing that I built, and it's using a different version of it, that's fine, it made that version. This is the actual LMS. Okay, QA helpers, those are little helper scripts that it made so that it can do its QA run, I can get rid of that.

391
01:04:10.470 --> 01:04:19.370
Sheena: Documentation, I'll typically review the documentation that it comes up with, because that's actually, like, client-facing. And then…

392
01:04:19.460 --> 01:04:24.809
Sheena: there's one thing that's interesting with the docs, is this thing, app structure. So, something I…

393
01:04:25.150 --> 01:04:37.879
Sheena: make automatically is this app structure file, and that shows me the dependencies between different apps within the thing. So I can see, like, okay, the educator interface depends on all of these things. Now it depends on deadlines, too.

394
01:04:37.880 --> 01:04:45.789
Sheena: And I'm like, okay, cool, that's fine. But if it was, like, the educator interface now depends on, I don't know,

395
01:04:45.960 --> 01:05:05.819
Sheena: or if it said, like, deadlines, depends on the educator interface, I'd be like, no, that doesn't make sense. So, this is a file that gets maintained constantly and updated automatically, and I always, always check this. Then for the actual code, like, let's see what's in here. I often, these days, won't look at templates,

396
01:05:06.400 --> 01:05:09.629
Sheena: Because they're just… strange…

397
01:05:09.800 --> 01:05:18.330
Sheena: collections of Tailwind classes, which gets to be a bit much, and it's, like, hard to visualize what it'll do. It's easier just to, like, look at a picture.

398
01:05:19.630 --> 01:05:29.700
Sheena: Let's see, are there any actual models that have changed? Yeah, so there are some things where it's like, okay, we're introducing new categories of things, we have notifications, what type of

399
01:05:29.700 --> 01:05:43.169
Sheena: notifications are being introduced at this point. People get notified if the deadline gets revoked, that sounds good. So it's more, like, targeted on, like, the functionality and the way things, interact with each other.

400
01:05:43.870 --> 01:05:44.690
Sheena: Yeah.

401
01:05:46.300 --> 01:05:49.430
Sheena: oopsies.

402
01:05:52.030 --> 01:05:55.439
Sheena: Well, okay, I think I have the wrong thing open here.

403
01:05:57.440 --> 01:06:11.110
Sheena: Alright, so that's Diffit, and that's how I review the code. And with DFIT, what I'll do often, like, when you've got a… when you've got it open, you can just, like, copy the file name from Diffit into Claude and say, like, I've got some questions about this.

404
01:06:11.110 --> 01:06:29.419
Sheena: why did you put this here? What is the purpose of this? And so I'll often, like, if something looks weird, or I'm just not sure why, something was done in a certain way, I'll ask a bunch of questions, or I'll say… or I'll say, like, hey, I don't want you to do this like this anymore, please update the skills and fix it. So it gets to a point where

405
01:06:29.510 --> 01:06:34.380
Sheena: You can iterate on the skills without necessarily always writing all the mark down yourself.

406
01:06:34.860 --> 01:06:36.960
Sheena: Alright,

407
01:06:37.020 --> 01:06:47.879
Sheena: Here, I'll often make some quick… quick fixes, but if there are any, like, major problems, it means I messed up a few steps back. Not the robot messed up a few steps back, it means I messed up a few steps back.

408
01:06:47.880 --> 01:07:00.629
Sheena: By either not specifying the spec properly, or letting scope creep in, or not looking at the plan properly, or something like that. There are certain mistakes it tends to make, and so the more you find, like.

409
01:07:00.630 --> 01:07:10.519
Sheena: bigger mess-ups over there, the more you can say, like, okay, cool, how can I refine my process so that this doesn't happen? So you start to refine not only, like, the fine-grained skills, but the process as a whole.

410
01:07:10.980 --> 01:07:21.390
Sheena: And, yeah, it's really important to fix problems early, because they get completely chaotic and out of hand. The technical debt still matters, so it's good to pay attention to your context.

411
01:07:21.620 --> 01:07:28.940
Sheena: find the bugs early, find the debt early, and keep your head in the game. Okay, so…

412
01:07:29.290 --> 01:07:32.760
Sheena: We've spoken about a bunch of things. Are there any questions now? Any more?

413
01:07:32.800 --> 01:07:46.410
Sheena: I've got some more to go through, alright, sweet. So, getting big things right efficiently is the next thing. So, like, if you build out your own version of Spectrum development, or whatever thing that you want to do.

414
01:07:46.420 --> 01:08:05.210
Sheena: you will end up at a point where you, like, write a… where you execute a command, and you just end up having to wait a bunch of time. It's like, sweet, I'm implementing the code now, and you're like, okay, how long is this gonna take? Should I go get some tea? Should I walk the dog again? The dog ends up having, like, a really good life.

415
01:08:05.210 --> 01:08:10.750
Sheena: What do you do? So, eventually you get to a point where you want to do things in parallel.

416
01:08:10.750 --> 01:08:30.159
Sheena: Or maybe things are taking a long time, and you want them to be faster. Maybe your laptop is starting to struggle, and you need to find ways of just, like, using up less RAM. Maybe you want to use your own attention more efficiently. So there's all sorts of different kinds of optimizations you'd want at this point in time.

417
01:08:30.529 --> 01:08:47.270
Sheena: So, the first thing that people tend to do is they think about how do I run these things in parallel? So, if I've got, like, a spec that's running about, like, implementing deadlines, and I've got another one about implementing messages, and I've got another one about…

418
01:08:47.270 --> 01:08:52.739
Sheena: I don't know, making announcements for new courses, or, like.

419
01:08:52.740 --> 01:09:08.340
Sheena: making some new course widgets, there could be, like, a bunch of these things happening at the same time, but if you've only got your repo cloned on your computer once, then it becomes kind of difficult, because you'd want to have feature branches, but now you have to have multiple clones of your repo. How do you handle that?

420
01:09:08.340 --> 01:09:14.329
Sheena: Git has something built in that handles that for you. So, who's heard of Git WorkTrees?

421
01:09:15.729 --> 01:09:25.410
Sheena: Okay, cool, so there's a couple of you. Alright, sit. So… I'll show you… so, so what I was showing you earlier on when I showed you that diff, it was actually a good word tree, so I'm just gonna…

422
01:09:25.540 --> 01:09:30.310
Sheena: Okay, let me… I'm gonna close that. Workspace.

423
01:09:38.359 --> 01:09:39.380
Sheena: Okay.

424
01:09:40.200 --> 01:09:41.149
Sheena: So…

425
01:09:41.590 --> 01:09:49.519
Sheena: this here is a clone of… this here is a clone of my repo, but if I look at it, it's kind of weird. It's got, like.

426
01:09:49.580 --> 01:10:09.119
Sheena: I don't know, branches, and GK, and hooks, and whatnot. It doesn't really look like a… like a Django project. And, when I cloned this, I actually cloned it as a bare repo, not as, like, a regular repo, so I didn't have all of the code inside it. But then I can say, get WorkTree list.

427
01:10:09.360 --> 01:10:24.599
Sheena: and it lists all of these things called WorkTrees, and a work tree is a branch of the repo, it's just that it's checked out into a specific directory. So, if I… so you can see right now, I'm in the main branch. Now, if I say CD,

428
01:10:25.100 --> 01:10:36.540
Sheena: update content from repos, one repo ownership, there's a reason for that phony name. Now I'm in that branch, and if I check what's inside here, this is like a… this is a Django project, so it's… it's got, like.

429
01:10:38.730 --> 01:10:47.889
Sheena: config directory, and, like, my settings.pi is in there, and then it's got my actual, like, applications in there, and stuff like that. And this is a, like.

430
01:10:48.020 --> 01:10:58.650
Sheena: equivalent to cloning the whole repo into another directory and checking out a specific feature branch. It's just that you can do it all from one place. And this is quite nice, because…

431
01:11:02.150 --> 01:11:20.589
Sheena: because I've got all of these things available. If I want to just, like, open up a, like, a code editor into one of these branches, I just open up… like, I don't need to wrangle things or anything like that. I can just say, like, cool, open up this directory, and now I'm in that branch, and I can add branches, and delete branches, and all of that, and…

432
01:11:20.590 --> 01:11:24.099
Sheena: Claude knows about this as well. So, typically what I'll do…

433
01:11:24.100 --> 01:11:31.940
Sheena: is I'll be on my main branch, and I'll say, okay, I want to start working on the spec, and then it'll make a branch for me.

434
01:11:31.950 --> 01:11:39.369
Sheena: for that spec, and it'll make a work tree for me for that spec, and then I can go and just, like, open it up and interact with it there if I want to.

435
01:11:40.350 --> 01:11:49.699
Sheena: So that's, like, the short version of Git WorkTrees. Like, it'll feel a little weird at first, probably, but if you're used to, like, feature branches and stuff like that, it'll be… it'll pick it up pretty…

436
01:11:49.770 --> 01:12:01.060
Sheena: pretty quickly, so that's the first thing, and that makes your time more efficient. But it does mean that you need to switch context yourself more often, because you'll have a bunch of things in progress at the same time.

437
01:12:01.670 --> 01:12:18.740
Sheena: The next thing is cost efficiency. Like, if you wanted the most beautiful, awesome code, maybe you'd want to use the best model all the time, but it gets expensive, so you typically want to use different models for different things. So I use a really dumb model for making Git commits.

438
01:12:18.800 --> 01:12:33.840
Sheena: And I use, like, a smarter model for making plans. And I don't need such a smart model for following the QA plan, because it literally just needs to follow the recipe and click on the right things. And so, using the right model for the job is helpful.

439
01:12:34.630 --> 01:12:39.720
Sheena: the next thing is managing your own attention. I think this is the crux for many people. I think, like.

440
01:12:41.130 --> 01:12:50.229
Sheena: Back in the day, when we were coding by hand all the time, context switching was considered universally bad.

441
01:12:50.370 --> 01:12:58.509
Sheena: And so meetings are bad, like, distracting anybody at any point in time is bad, and now efficient context switching is kind of the job.

442
01:12:58.620 --> 01:13:06.400
Sheena: And that is quite a mental shift to… to go through. So, like, the way I think about it is it's about…

443
01:13:07.020 --> 01:13:25.769
Sheena: like, producing good code has always been about attention management, not necessarily about not switching context. It's about paying attention to the right thing at the right time and setting your squishy human brain up for success. And so, finding ways to do that better is a big deal. Avoiding scope creep is a part of that battle.

444
01:13:25.970 --> 01:13:30.930
Sheena: So, like, I'll show you what I'm doing at the moment on that front. Do I have it open?

445
01:13:31.130 --> 01:13:35.200
Sheena: Where was it?

446
01:13:35.750 --> 01:13:41.310
Sheena: I think it was, where was it?

447
01:13:41.490 --> 01:13:45.159
Sheena: Give me just one moment, because I had it open a moment ago, and I think I…

448
01:13:45.530 --> 01:13:47.000
Sheena: Put it somewhere weird.

449
01:13:48.560 --> 01:13:51.510
Sheena: So… Oops.

450
01:13:55.060 --> 01:14:00.549
Sheena: So what I've got at the moment, like, so when I started working on this workflow,

451
01:14:00.870 --> 01:14:02.069
Sheena: Where are we?

452
01:14:02.160 --> 01:14:18.249
Sheena: what I ended up doing was having just, like, a bunch of VS Code instances open, so I'd have, like, a bunch of workspaces, and I'd just switch between them and be like, do you need anything? Do you need anything? Do you need anything? And I just answered their questions and kind of cycle. And it was very tedious and horrible.

453
01:14:18.250 --> 01:14:27.080
Sheena: But now, what I've got is a little dashboard, and it tells me about all of the specs that are currently in progress.

454
01:14:27.130 --> 01:14:38.960
Sheena: And it'll say, cool, this thing's at this phase, it's waiting for me to review the code. Okay, a bunch of them are waiting for me to review the code. Some of them have questions for me and whatnot. I can see what it wants to work on next.

455
01:14:39.150 --> 01:14:40.840
Sheena: And then I've got this inbox.

456
01:14:40.960 --> 01:15:00.580
Sheena: And I basically come here, and I answer its questions, and I look at what it tells me to look at. And this is really nice, because then I can just, like, do things in one go, and then I can go and work on something else that actually requires more focused attention. Then I can come back here, so I'm less, like, checking on a million things, and more just, like.

457
01:15:00.680 --> 01:15:11.130
Sheena: Setting thresholds and saying, like, cool, you can work on 3 things at the same time, please, and this is how many work trees you can have open at the same time, and then…

458
01:15:11.130 --> 01:15:20.699
Sheena: it helps. So, like, since I've set this up, I've been able to get a lot more done a lot more quickly without as much distraction.

459
01:15:20.770 --> 01:15:24.270
Sheena: Yeah, so that's my current approach.

460
01:15:24.330 --> 01:15:36.169
Sheena: I do expect it'll iterate some more. So, yeah, that's pretty much it. You can copy my approach if you want to, but I do think it makes sense for you to choose your own adventure.

461
01:15:36.220 --> 01:15:46.830
Sheena: I think it's useful to be structured, and to chase diminishing returns, and to focus on what your actual project needs. And, like.

462
01:15:47.210 --> 01:16:03.250
Sheena: I think it's very important to look at your old mental habits, and the old things that used to be considered best practice, and revise those, and say, like, okay, context switching is necessary, how do I do it well? This thing is necessary now, how do I do it well? How do I build the machine that builds the machine?

463
01:16:03.250 --> 01:16:07.290
Sheena: It… it is challenging to… to go through this.

464
01:16:07.300 --> 01:16:12.259
Sheena: And I think the other thing that I found quite useful to think about is just, like.

465
01:16:13.120 --> 01:16:27.410
Sheena: like, you don't necessarily need to start off with the biggest, fanciest tool. Like, do what works for you, and then when you hit a wall, or hit, like, a frustration, then say, how do I get through this frustration, instead of trying to over-engineer from the beginning.

466
01:16:27.410 --> 01:16:42.679
Sheena: Like, if I tried to come up with the system that I have now as a first step, I would have been, like, running headlong in the wrong direction, and just writing a whole lot of messy code, but now it's… it's working pretty well, and that's because it was built up piece by piece.

467
01:16:42.770 --> 01:16:58.890
Sheena: Like, a lot of the practices of software engineering come into Markdown engineering as well, like, the same things about loose coupling, and keeping things dry, and just organizing your stuff well. It's…

468
01:16:59.050 --> 01:17:02.550
Sheena: Like, a lot of the same thinking comes into play, and…

469
01:17:03.720 --> 01:17:14.980
Sheena: Yeah, I guess that's… that's that point. So it's… it's worth just trying to see how you can take your existing skills and adapt them for this, and just solve problems as you find them. Yeah.

470
01:17:15.300 --> 01:17:17.809
Sheena: That is… that is all, yeah.

471
01:17:18.820 --> 01:17:26.509
Sheena: These slides should be available over there, but I'll also share a link in a little bit if you would like them. Yeah, Gabor?

472
01:17:26.930 --> 01:17:41.980
Gabor Szabo: Yeah, definitely. So, first of all, now that you have ended the presentation, first of all, let me thank you for the presentation. I'll definitely include a link to whatever you have on the QR code to be under the video as well.

473
01:17:42.440 --> 01:17:51.809
Gabor Szabo: I think one question I just wanted to ask, so what I did recently, building some tool that has,

474
01:17:53.780 --> 01:17:58.359
Gabor Szabo: List of menus, or keyboard, mapping, or whatever.

475
01:17:58.450 --> 01:18:13.120
Gabor Szabo: And what… and I keep asking the AI to update the specification with my prompts, so in a slightly different way. I write the prompt, I tell it to add some feature, and I ask it to update the specification, so

476
01:18:13.120 --> 01:18:21.999
Gabor Szabo: at one point, hopefully, in the future, I'm going to review the specification and update it there, so that's the idea. The question is,

477
01:18:22.060 --> 01:18:29.140
Gabor Szabo: one of the things I noticed is that, for example, I asked it to have a…

478
01:18:29.350 --> 01:18:34.499
Gabor Szabo: Help screen, where it lists all the keyboard shortcuts.

479
01:18:34.660 --> 01:18:51.810
Gabor Szabo: And now it has it, the same text, the same thing is explained in the spec as well, and also in the code, in the help, and also obviously implemented somewhere in the code. So at one point, in one of the applications, what I… I asked it to

480
01:18:51.940 --> 01:18:55.760
Gabor Szabo: move the help screen out into a Markdown file.

481
01:18:56.000 --> 01:19:08.670
Gabor Szabo: there are several of these help screens, because… based on what screen we are on, I put it on them in a Markdown file, and then I told the spec to refer to that Markdown file.

482
01:19:08.670 --> 01:19:16.229
Gabor Szabo: So now I have the help screen and the specifications, basically, referring to the same thing.

483
01:19:17.370 --> 01:19:20.590
Gabor Szabo: Any comments, any ideas?

484
01:19:20.590 --> 01:19:34.249
Sheena: I think that's good. I think that's good, because, like, in the end, the most precise way to specify something is in code, and so if you have a piece of code that's super clear, then you can just say, look at that, don't reinvent the wheel, because, like,

485
01:19:34.250 --> 01:19:49.249
Sheena: Early on, I said, you shouldn't ask Claude to initialize itself and make its own, ClaudeMD file, and that's because what it'll do is it'll look at your code and take all of the most obvious things, and then say, like, here's the stuff that I didn't need to think too hard about.

486
01:19:49.250 --> 01:20:03.220
Sheena: And I'll put it over here and load it into context every single time. And so, avoiding that and just saying, like, okay, if the code is well-structured, just look in the right place, I think that that's… that's much better. So I think that that makes sense in keeping things dry.

487
01:20:03.280 --> 01:20:09.180
Sheena: Yeah, it's a… it's something that I constantly bump up again… against as well, because you…

488
01:20:09.490 --> 01:20:17.329
Sheena: You want your, like, markdown files to have just enough information that they don't need to dig and make assumptions, but if…

489
01:20:17.630 --> 01:20:27.210
Sheena: the answers are in the code in a very, like, obvious and clear way, then you shouldn't need to, like, re-explain it, in the docs, in the markdown.

490
01:20:27.480 --> 01:20:40.340
Gabor Szabo: Yeah, that's actually a more generic thing of what I was… what I've been thinking of, that in the old days, like, 2 weeks ago, we…

491
01:20:40.770 --> 01:20:47.210
Gabor Szabo: We said that, that, we had this discussion whether the code should have comments.

492
01:20:47.350 --> 01:20:58.470
Gabor Szabo: Or, it should be obvious, and you don't have… you don't need comments, because the comments only can get out of sync from the code.

493
01:20:58.570 --> 01:21:08.879
Gabor Szabo: And so there was this rule of saying, okay, you should have long function names that would explain the things instead of having a short function name and then a comment explaining what the function does.

494
01:21:09.320 --> 01:21:10.650
Gabor Szabo: It's correct.

495
01:21:10.850 --> 01:21:21.720
Gabor Szabo: But now that we have the same information, or at least in some cases, we have it in the spec file, or some… somewhere, so maybe all these things is…

496
01:21:22.210 --> 01:21:36.069
Gabor Szabo: So it's unclear to me, actually, how much is it needed, really, by the various Agentic tools to also explain them in the… in some specs file, or if it would be better just to refer them to

497
01:21:36.070 --> 01:21:42.790
Gabor Szabo: to the code. Maybe I refer them to the actual function names, I'm not sure.

498
01:21:42.790 --> 01:21:48.090
Gabor Szabo: How to avoid… a duplication of this information, which I think what.

499
01:21:48.090 --> 01:21:48.880
Sheena: Yeah.

500
01:21:49.310 --> 01:22:04.010
Sheena: Yeah, it's… it's tricky. Like, I'm also a big fan of self-documenting code. It's like, you're, like, good… good code makes its intentions clear. And sometimes you need to add comments to make that happen, but most of the time, you can just, like.

501
01:22:04.110 --> 01:22:23.020
Sheena: be clear in terms of, like, the algorithms you use and the names of the things. So yeah, I'm… I'm with you on that. It's… it's a little bit tricky with Claude. It's, like, something that I constantly have to, like, iterate on. It's not something that I've got, like, the solution for, and I think it's because it is a…

502
01:22:23.570 --> 01:22:27.430
Sheena: it is a difficult thing. So, like, even with comments, right?

503
01:22:27.430 --> 01:22:49.549
Sheena: You could comment every single function, and every single variable, and every single line if you wanted to, and that would be a terrible thing to do. Or you could write self-documenting code, and then just leave comments in for certain things, and those certain things would be like, why did we use this approach instead of that approach, and that sort of thing. And so, the comments are, like, an extra layer of intention and reasoning.

504
01:22:49.550 --> 01:22:52.379
Sheena: It's not like you're paraphrasing the code now.

505
01:22:52.380 --> 01:23:05.320
Sheena: And Claude and other AIs, probably, as well, have a habit of just, like, paraphrasing the code and saying, like, now we've got two copies of this information, and so you should have to battle against that. That said,

506
01:23:05.900 --> 01:23:11.639
Sheena: It's… It's good to give it, like, some idea about where to look for things, and…

507
01:23:11.970 --> 01:23:14.079
Sheena: Like, something that I've…

508
01:23:14.190 --> 01:23:21.199
Sheena: a way that I think about, like, working on bigger projects is about, like, keeping options open.

509
01:23:21.200 --> 01:23:23.200
Sheena: So, if I'm…

510
01:23:23.200 --> 01:23:44.780
Sheena: working on this learner management system. I know that I'm going to need, like, a ton of different pieces of functionality over time, and if I write in a way that I'm, like, not careful about keeping my options open, then I sort of paint myself into a corner, and things become a bit rigid and hard to change, and now, like, if I want to change this, I have to, like, do these crazy database migrations and stuff like that.

511
01:23:45.770 --> 01:23:55.410
Sheena: And so, like, whenever I'm building something, I need to think about keeping those options open and not… not locking things down and making it too rigid.

512
01:23:55.570 --> 01:24:07.610
Sheena: But the… but then there are certain things where I do want to sort of, like, lock it down and be like, okay, cool, like, once… once people… once deadlines are implemented like that, that's kind of how they work.

513
01:24:07.860 --> 01:24:18.040
Sheena: and you, as the… as the human, you have an idea of, like, where you need to maintain flexibility and where you don't. And so, I think, like, part of…

514
01:24:18.380 --> 01:24:36.769
Sheena: the challenge of Claude or whoever, like, copying code, effectively, into the docs is, like, now it's become this extra layer of rigidity. It's like, now it must be this way. And so you need to decide on where, like, the source of truth is and keep things dry, but you also need to direct it

515
01:24:36.770 --> 01:24:38.529
Sheena: And also, kind of.

516
01:24:39.300 --> 01:24:56.229
Sheena: let it have some idea of, like, the longer-term goal and picture. It's like, no, we need this to be flexible in this way, going forward. So, yeah, it's a bit of a rambly answer, but I don't know if there is, like, one perfect solution, but I think it's a problem that many people are facing.

517
01:24:56.230 --> 01:25:06.500
Sheena: it's, literally on my list of things to clean up in the near future, because I've been looking more at the skills and being like, oh no, it's decaying again, let me sort that out.

518
01:25:06.500 --> 01:25:09.169
Sheena: Yeah, there's debt.

519
01:25:10.790 --> 01:25:11.750
Gabor Szabo: Yeah, thanks.

520
01:25:12.160 --> 01:25:25.220
Gabor Szabo: Anyone who would like to ask any questions, still on the recording, you can feel free to ask it now, either just asking or in the chat, and then…

521
01:25:25.340 --> 01:25:26.639
Gabor Szabo: We'll look at it.

522
01:25:26.800 --> 01:25:39.300
Gabor Szabo: Then, if we run out of such questions, then we can stop the recording and get onto the free chat session, free chat part of the session, or of the meeting.

523
01:25:42.600 --> 01:25:47.259
Gabor Szabo: I, I definitely really enjoyed this presentation.

524
01:25:47.680 --> 01:25:49.029
Gabor Szabo: Thank you very much.

525
01:25:49.550 --> 01:25:57.929
Gabor Szabo: Yeah, it seems people are now… overfund, so… and so…

526
01:25:57.930 --> 01:25:59.169
Sheena: A lot of info.

527
01:25:59.170 --> 01:26:03.449
Gabor Szabo: Yeah, it was… it was a lot… it was a lot, and we have to digest it.

528
01:26:03.670 --> 01:26:08.240
Gabor Szabo: Definitely. So, let's end the session.

529
01:26:08.850 --> 01:26:12.439
Gabor Szabo: Oh, SMS… Sorry?

530
01:26:12.440 --> 01:26:26.070
Sheena: I have a question for people, if they're, willing to answer, like, okay, so we covered a bunch of different things. What was, like, one idea or technique or thing that you would like to try out or explore?

531
01:26:27.350 --> 01:26:30.809
Sheena: Maybe in the next… next little while, in the next week or so.

532
01:26:31.450 --> 01:26:34.749
Sheena: There's something like, oh, I need that, or like, oh, that looks interesting.

533
01:26:38.220 --> 01:26:42.370
joseph: TFIT is definitely a tool to look into.

534
01:26:43.620 --> 01:26:43.950
Sheena: C.

535
01:26:45.010 --> 01:26:53.100
Lilian: I think, for me, I thought the dashboard that you had was really interesting. Was that something you built yourself?

536
01:26:53.590 --> 01:27:01.839
Sheena: I got Claude to do it for me, so I started off, that's also something that I iterated on, so I just made, like, an extra

537
01:27:01.840 --> 01:27:16.990
Sheena: like, repo, and I called it Control Plane, and I was like, okay, I need to care about this repo, this repo, this repo, this one relies on that, da-da-da, and this one's following… these ones are following this deck-driven development workflow, but, like, sometimes they need to change this other thing, so I, like, just wrote out, like.

538
01:27:16.990 --> 01:27:19.050
Sheena: How the things relate to each other.

539
01:27:19.060 --> 01:27:37.180
Sheena: And then I said… I said, like, okay, I'd like you to orchestrate these things. I'm gonna give you a queue of specs that I'd like you to start, or, like, a way to make decisions. So it's like, okay, if there's a bug, always fix the bug first, and then work on this, like, effort, and then work on this effort after that, and…

540
01:27:37.980 --> 01:27:43.220
Sheena: And then I was like, okay, cool, so I can start things on its own, but I still need to go and, like, look.

541
01:27:43.220 --> 01:28:02.650
Sheena: And then I was like, alright, make an inbox.md file, and I will just go and answer questions in the inbox file. And I did that for a while. I was like, okay, okay, this is nice, but I kind of like to see something. Can you turn this into a dashboard for me? And so it was, again, like, an iterative thing. It wasn't just like, I want a dashboard to manage this stuff. It was like.

542
01:28:02.810 --> 01:28:11.990
Sheena: almost like starting off with the data structures and what I needed, and then putting a face on it. And the old, like, markdown files are still there, I can show you.

543
01:28:12.090 --> 01:28:18.640
Sheena: So… Joey, we are on that screen over there.

544
01:28:19.250 --> 01:28:20.660
Sheena: Yeah, so…

545
01:28:23.410 --> 01:28:35.769
Sheena: the… okay, so there's a lot of stuff going on there. If you look at Inbox or MD, like, this… this has, like, a web face. It also has this, so I can interact with it here, it's just, like, it's not as cool.

546
01:28:35.850 --> 01:28:51.699
Sheena: And… so I wanted something cool, and I wanted a way of, like, seeing… like, seeing what things are doing. And the other thing that's really interesting with this is that it keeps track of everything that it did, and how…

547
01:28:52.230 --> 01:29:02.529
Sheena: how many tokens everything used, so it's like, oh, okay, cool, QA, use this many. Finishing the work tree, use this many. Then we rebased, we started, it used this many.

548
01:29:02.530 --> 01:29:22.999
Sheena: And that's been really nice as well, because then I can say to it, like, okay, where are most of the tokens going, and is there any, like, weird, repetitive stuff happening in there that I can remove? It's like, oh yeah, this is going… this seems to be happening, like, a few times over. It's like, okay, cool, let's clean that up, and now it's more efficient. So this, like, having everything…

549
01:29:23.000 --> 01:29:25.470
Sheena: Controlled in one place is actually…

550
01:29:25.490 --> 01:29:31.059
Sheena: yeah, this is, like, a big unlock. It's still something I'm working on, because there's a lot about it that's just a bit…

551
01:29:31.170 --> 01:29:37.550
Sheena: cranky, like, not that great. Yeah, but it's working pretty nicely.

552
01:29:38.690 --> 01:29:43.839
Gabor Szabo: There is a question in the chat, which is… I wouldn't agree, actually, I wanted to ask something similar.

553
01:29:44.350 --> 01:29:51.509
Gabor Szabo: Is this… is this, some public thing that we can reuse, or base on it, our own dashboard?

554
01:29:51.780 --> 01:30:11.510
Sheena: So this is very… like, it's… it's so coupled to my projects and how I work and my spectrum development workflow that I don't think it would be… I don't think it's fit for human consumption, and I'm still working on it. It's also got, like, a lot of my own, like, personal information in here. Not, like, personal, but, like…

555
01:30:11.590 --> 01:30:16.510
Sheena: For example, information about…

556
01:30:17.690 --> 01:30:22.870
Sheena: let's see… information about the different projects that I'll… that I'm working on, and that kind of thing, where is it even?

557
01:30:22.970 --> 01:30:24.440
Sheena: subway.

558
01:30:25.980 --> 01:30:35.730
Sheena: manage projects. So it's got, like, all these different things that I'm working on that it knows about that definitely should not be, like, you don't want to see my to-do list.

559
01:30:36.280 --> 01:30:38.940
Sheena: Maybe at some point I will,

560
01:30:39.090 --> 01:30:47.340
Sheena: But, like, one of the things that I said earlier on is that you get all these plugins that are just off the shelf that you can grab and use, and that's nice and all.

561
01:30:47.680 --> 01:30:48.640
Sheena: But…

562
01:30:49.070 --> 01:31:06.279
Sheena: this system came from, like, my own workflows and my own, weird brain, which might not match your weird brain, and, like, my ways of wanting to pay attention to things and whatnot. I think, like, to make this into something that other people can use.

563
01:31:06.520 --> 01:31:08.999
Sheena: like, I can do it, I think.

564
01:31:10.720 --> 01:31:21.670
Sheena: Yeah, I think it can be done. I think it can be done. It would need to be flexible and not just plug into my workflow, though. Because maybe somebody else is using SpecIt or, something else.

565
01:31:22.020 --> 01:31:28.840
Sheena: And my spec-driven development workflow doesn't 100% match up with everybody else's. It's…

566
01:31:29.160 --> 01:31:42.089
Sheena: by how you work trees in different ways, and that kind of thing. So, maybe, maybe? I think maybe just, like, explaining how I made it is better, because it wasn't that hard to make. It really didn't take that long to make.

567
01:31:42.280 --> 01:31:42.870
Gabor Szabo: Yeah.

568
01:31:43.530 --> 01:31:47.220
Gabor Szabo: And the element that you're building, is that public, open source?

569
01:31:47.740 --> 01:31:49.070
Sheena: The LMS…

570
01:31:49.590 --> 01:31:58.450
Sheena: My intention is to make it open source, yeah. I haven't decided on a license yet, but that is the intention. So…

571
01:31:58.940 --> 01:32:01.840
Sheena: the way I like to explain it,

572
01:32:02.180 --> 01:32:14.630
Sheena: and how I'm thinking about as construction. Like, I spoke about it a little bit already, about how you can just, like, take out whole apps and put in new apps. So, like, let's say, for example, you wanted to… like, out of the box, it just works, so it's like a clever textbook.

573
01:32:14.650 --> 01:32:29.129
Sheena: But let's say you wanted to teach some software developers how to be professionals, and you needed a Kanban board, you could just, like, pull out the whole learner-facing interface and put in a new one, and, like, all the stuff behind the scenes will just work so long as you stick to the, like, coding interface.

574
01:32:29.160 --> 01:32:39.319
Sheena: And so it's more like… it's a bit… like, I try to think of it as, like, a framework for building LMSs, with, like, all the right things in place, and then you can just… if you can code, you can make a dance.

575
01:32:40.640 --> 01:32:45.269
Sheena: So I do want to… I do want to open source this and find some other ways to use it.

576
01:32:48.330 --> 01:32:52.560
Gabor Szabo: Excellent. Any more questions, comments from the audience?

577
01:32:54.670 --> 01:32:58.729
Gabor Szabo: I can go on, I have one more, but to start meeting for others as well.

578
01:32:59.760 --> 01:33:00.320
Gabor Szabo: I would…

579
01:33:00.320 --> 01:33:01.330
Sheena: Anything…

580
01:33:01.330 --> 01:33:02.289
Gabor Szabo: Sorry? Yeah, yeah.

581
01:33:02.290 --> 01:33:03.450
Sheena: coverage?

582
01:33:03.450 --> 01:33:10.560
Gabor Szabo: I'd definitely love to have another session with you, if it's possible, if you have time, where we

583
01:33:10.750 --> 01:33:14.980
Gabor Szabo: where you… go over,

584
01:33:16.000 --> 01:33:33.709
Gabor Szabo: hands-on, that's a hands-on, it would be a hands-on, like, building something like this, maybe something way smaller, of course, either doing it that you're just showing how you do it, or doing it in a pair programming style, that you are telling me what to do, and I'm doing it.

585
01:33:33.950 --> 01:33:49.690
Gabor Szabo: so people see my screen, and I ask questions back when I don't understand how to do it, so it's… it's… it's a nice way, I think, it's a nice back and forth way to… to have a session. Also, with… with the… also with the…

586
01:33:49.930 --> 01:33:53.129
Gabor Szabo: So I would… definitely would like to see all the…

587
01:33:53.270 --> 01:34:04.389
Gabor Szabo: the steps that you took, from all the planning, and the research, and the planning, and all these steps, I've been trying to go through that for… with something much smaller, probably.

588
01:34:04.390 --> 01:34:17.970
Gabor Szabo: Or going through this one, but it's up to you, and also with the panel, I mean, what you just actually mentioned, that maybe it's a good idea to show how it was built, so yeah, that would be a definitely nice

589
01:34:17.990 --> 01:34:22.900
Gabor Szabo: session. We'll discuss it off the video, okay?

590
01:34:22.900 --> 01:34:25.330
Sheena: Okay, rock on. Sweet.

591
01:34:25.630 --> 01:34:26.120
Gabor Szabo: Yeah.

592
01:34:26.120 --> 01:34:26.440
Sheena: Yeah.

593
01:34:28.090 --> 01:34:33.400
Sheena: Are there any other, like, bits and pieces that people would like to try out on their own?

594
01:34:37.470 --> 01:34:38.190
Gabor Szabo: Yeah.

595
01:34:38.530 --> 01:34:39.720
Gabor Szabo: Thank you.

596
01:34:40.020 --> 01:34:40.990
Lilian: Oh, hello. I'm sorry.

597
01:34:40.990 --> 01:34:41.760
Gabor Szabo: Go ahead.

598
01:34:41.760 --> 01:34:42.080
Sheena: Definitely.

599
01:34:42.080 --> 01:34:48.880
Lilian: I… I want to try out the, spinning up multiple sub-agents in parallel.

600
01:34:49.650 --> 01:35:00.420
Sheena: Okay, nice. It's surprisingly easy to do. You just say, use multiple sub-agents in parallel, and then it does. Like, you just tell it to, you don't… it's, like, not…

601
01:35:01.870 --> 01:35:12.839
Sheena: Yeah, it's not too tricky to do it. It's… the tricky part is just knowing when to, but if you just think about, like, protecting context and when you want to go faster, then that's pretty good.

602
01:35:20.550 --> 01:35:21.420
Sheena: Okay.

603
01:35:30.520 --> 01:35:33.509
Gabor Szabo: Okay, more comments, questions, final notes?

604
01:35:34.880 --> 01:35:35.890
Gabor Szabo: From you?

605
01:35:37.110 --> 01:35:41.829
Gabor Szabo: No? Other people? No. Okay, so I'll say a few words.

606
01:35:41.990 --> 01:35:49.390
Gabor Szabo: Again, thank you very much for the presentation, it was really, really excellent, I really loved it. I'll have to watch it for 2-3 more times.

607
01:35:49.940 --> 01:35:59.369
Gabor Szabo: But it's really good. And thanks, everyone. There is actually… now there is a question. Are you familiar with Conductor?

608
01:36:00.230 --> 01:36:05.399
Sheena: I have not used Conductor, I'm not familiar with it, I'm looking at it now. It does look pretty cool.

609
01:36:05.610 --> 01:36:09.679
Sheena: It might do something similar to what I'm doing.

610
01:36:13.150 --> 01:36:13.880
Gabor Szabo: Okay.

611
01:36:14.100 --> 01:36:24.259
Gabor Szabo: Good. Okay, so thank you very much for the presentation. It was excellent. Thank you, everyone, for asking all the questions, and thank you, everyone, just to participating here.

612
01:36:25.930 --> 01:36:36.080
Gabor Szabo: And thank you everyone who were watching the video, and please follow the channel and like the video. It will help it get more, even more views.

613
01:36:36.260 --> 01:36:48.850
Gabor Szabo: And, remember that below the video, you will find the notes, various things that you… that, you were… that were mentioned, I will link… link to them, wherever we can.

614
01:36:48.850 --> 01:37:03.349
Gabor Szabo: And also, you'll find the link to the future events, so definitely check them out and see if anything interests you, or if you would like to give a presentation, and then we can talk about that.

615
01:37:03.600 --> 01:37:14.659
Gabor Szabo: Thank you very much, and see you… well, those people who are here, see you after the video, and those people in the YouTube channel, see you at some future events. Thank you very much, bye-bye.

