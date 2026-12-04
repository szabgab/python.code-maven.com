---
title: "Testing invariants, not just examples: Property-based testing with Hypothesis"
timestamp: 2026-12-04T08:30:01
author:
published: true
description:
tags:
---

## Future events

[Code Maven online](https://live.code-maven.com/)

## Description

Some calculations are too important to get wrong, but surprisingly difficult to test. They often live inside code that also talks to a database, calls an API, or depends on a framework, making even a simple test complicated.

What if we could take the calculation out of all that and test it on its own?

In this talk, we'll take a small piece of logic from a real application and turn it into a plain Python function. We'll start with the kind of example-based tests we're all familiar with. Then we'll ask a different question:

What should always be true, no matter what numbers we give it?

That shift takes us from testing individual examples to testing invariants (rules that should hold for every valid situation).

We'll use Hypothesis to explore those rules automatically. Instead of deciding in advance which examples to test, we let the computer generate many different situations and try to find one that breaks the rule. And when it does, Hypothesis reduces the problem to a small example that makes the bug easier to understand.

The examples are deliberately small, and you don't need any domain knowledge. The goal is to explore a way of thinking about code and tests that can help when a calculation is buried inside a larger application.

Level: Intermediate, comfortable with Python functions and basic testing with pytest or unittest.

## Bio

[Marlene Marchena](https://www.linkedin.com/in/marlene-marchena-23109329/) is a data scientist and Python developer with a background in decision support, particularly in credit risk and supply chain planning. She is now working independently on inventory replenishment and supply chain analytics.

Marlene is also the organiser of [PyLadies Brussels](https://www.meetup.com/pyladies-brussels/), where she helps create opportunities for people to learn and share knowledge about Python.


## Slides

* [Testing invariants, not just examples: Property-based testing with Hypothesis](https://media.code-maven.com/slides/Testing-invariants-slides.pdf)

## Links

* [Marlene Marchena](https://www.linkedin.com/in/marlene-marchena-23109329/)
* [PyLadies Brussels](https://www.meetup.com/pyladies-brussels/)
* [Maaz, DeVoe, Hatfield-Dodds, Carlini (2025). Agentic Property-Based Testing: Finding Bugs Across the Python Ecosystem](https://arxiv.org/abs/2510.09907)
* [Hypothesis documentation](https://hypothesis.readthedocs.io/)
* Anthropic, Property-based testing: [Finding bugs across the Python ecosystem with Claude and property-based testing](https://www.anthropic.com/research/property-based-testing)
* [Pytest parametrization](https://docs.pytest.org/en/latest/example/parametrize.html)

{% youtube id="RcwI-kmSbqk" file="2026-12-03-Testing-invariants-not-just-examples-Property-based-testing-with-Hypothesis-Marlene-Marchena.mp4" %}


## Timestamps

* 00:00 Introduction by Gabor Szabo
* 01:34 Marlene describing the problem
* 03:53 Introduction by Marlene Marchena
* 06:37 Why now in the age of AI? Is it still relevant?
* 08:39 Q: Does it mean that the AI uses Hypothesis?
* 09:49 What a failing property can reveal?
* 11:38 First example: ordering from a supplier
* 13:24 The `round_order` function in Python
* 14:30 The tests we all write to check this function
* 16:07 A different question: What must be true for every input? (rules)
* 17:04 Always whole boxes. The `@given` decorator. The assertion is a rule, not a specific expected value.
* 18:59 What Hypothesis says - Failing test case.
* 19:35 Why nobody wrote that test?
* 20:40 Shrinking - find the a failing test with the smallest values.
* 21:30 Q: Does Hypothesis know that these are the same problems? It probably does not matter.
* 22:45 The fix: change the order of two steps
* 24:13 Q: Why can someone order an amount that is not a multiple of the size of the box?
* 27:05 Anecdote of a wholesales organization: toothbrushes.
* 30:17 Q: Based on your example, seems like this might be a good tool for checking for promo/discount stacking rules :)
* 30:40 Data should be checked when you put them in the database.
* 32:07 Q: What is the advantage of using Hypothesis as opposed to use the Pytest parametrization features?
* 34:35 Keeping the case using the `@example` decorator. (similar to parametrization)
* 35:01 Second example: split an amount.
* 36:42 Rule: The shares must add up to the total.
* 38:10 The fix: the largest remainder method
* 40:01 Where do properties come from?
* 41:03 So far: bugs in the code - a failing test is not always a programming error
* 41:32 A combination nobody imagined
* 44:29 Correct, and still wrong
* 45:49 Three levels of correctness
* 47:05 Who is wrong?
* 48:35 Limitations of Hypothesis
* 49:56 Q: How does Hypothesis raise the question in the example of 20 wasted units? - You still need human judgment.
* 52:31 How do we know that the properties we test describe the problem we want to solve?
* 54:01 Q: If this was a real world example with expiring units, what was the real world solution?
* 56:34 Q: `@example` guarantees to run this specific case.
* 58:53 Q: Why would you use Hypothesis and not ask one of the AI models to write the tests for you?


## Transcript

1
00:00:01.620 --> 00:00:11.740
Gabor Szabo: So, hello and welcome to this session, this could be one session. My name is Gabor, I am the organizer of these, these events, I'm from Israel.

2
00:00:11.740 --> 00:00:27.090
Gabor Szabo: And I teach Python, and I teach… just a second, sorry, I forgot to turn off the sound here. I teach Python, I teach Rust, and I teach AI these days.

3
00:00:27.680 --> 00:00:41.580
Gabor Szabo: And I would really like to welcome Marlene. Thank you for agreeing to give this presentation, and I would like to thank all the people who joined us today for this event.

4
00:00:42.590 --> 00:00:49.490
Gabor Szabo: You can… you have the opportunity to ask questions, and we already had a nice mingling session.

5
00:00:49.610 --> 00:00:58.239
Gabor Szabo: If you're watching on YouTube, then start by liking the video, don't forget that, that's a really important part of the video recording.

6
00:00:58.650 --> 00:01:03.039
Gabor Szabo: Follow the channel, And, below the video, you will find

7
00:01:03.050 --> 00:01:16.929
Gabor Szabo: A few links. Specifically, you will find a link to the upcoming events, future events, where you can also find recordings from earlier events, and you will find a link to various notes and links about this presentation.

8
00:01:16.930 --> 00:01:26.129
Gabor Szabo: So that's a good way to follow things. And I really hope that you… I will see you at one of our future events.

9
00:01:26.180 --> 00:01:29.150
Gabor Szabo: In person, or, well… In Zoom.

10
00:01:29.620 --> 00:01:33.350
Gabor Szabo: With that said, Marlene, I think the stage is yours.

11
00:01:34.010 --> 00:01:47.119
Marlene Marchena: Okay, thank you, Gabor. Thanks a lot for inviting me, and thanks, everybody, for joining me tonight, for the person from New Zealand in this very early in the morning.

12
00:01:48.180 --> 00:01:56.740
Marlene Marchena: Okay, I… I'm going to start this presentation asking a question.

13
00:01:57.250 --> 00:02:01.340
Marlene Marchena: Have… have you ever changed the function?

14
00:02:01.510 --> 00:02:06.379
Marlene Marchena: Ran a test, and discovered that something else was broken.

15
00:02:07.150 --> 00:02:20.010
Marlene Marchena: That's something you hadn't even thought about with you, who made… When you made the change… Broke your code.

16
00:02:21.420 --> 00:02:25.929
Marlene Marchena: I don't know, but I suppose that for most of you, yes.

17
00:02:26.740 --> 00:02:32.189
Marlene Marchena: And… this is… Actually, it happens a lot with me.

18
00:02:33.170 --> 00:02:39.279
Marlene Marchena: When I change a function, and run tests.

19
00:02:39.640 --> 00:02:43.530
Marlene Marchena: the test is broken. I have done that several times.

20
00:02:43.930 --> 00:02:49.990
Marlene Marchena: And that made me think and wonder if there is a… a way.

21
00:02:50.150 --> 00:02:54.720
Marlene Marchena: That instead of testing, Examples?

22
00:02:56.810 --> 00:03:00.310
Marlene Marchena: It will be possible to test Just it.

23
00:03:00.460 --> 00:03:02.580
Marlene Marchena: Rules or properties.

24
00:03:04.970 --> 00:03:10.390
Marlene Marchena: By doing this question, I discovered that actually…

25
00:03:10.940 --> 00:03:17.159
Marlene Marchena: this… this possibility exists, and this is, I hope I discovered a hypothesis Library.

26
00:03:18.900 --> 00:03:23.380
Marlene Marchena: Well, today, I want to explore with you

27
00:03:24.030 --> 00:03:29.590
Marlene Marchena: What happens when we stop asking whether it's a function's

28
00:03:29.820 --> 00:03:39.999
Marlene Marchena: returns, expected, answer with… with particular inputs, and we start to think about what,

29
00:03:40.960 --> 00:03:46.770
Marlene Marchena: We asked what, If, instead of doing that.

30
00:03:47.150 --> 00:03:49.540
Marlene Marchena: We start to think about properties.

31
00:03:52.260 --> 00:03:55.600
Marlene Marchena: Okay, I'm Marlene Marchena.

32
00:03:55.940 --> 00:03:58.180
Marlene Marchena: I'm a data scientist.

33
00:03:58.340 --> 00:04:00.820
Marlene Marchena: with a Python developer.

34
00:04:01.470 --> 00:04:03.040
Marlene Marchena: I know.

35
00:04:03.920 --> 00:04:06.759
Marlene Marchena: pilot dispersal Organizer.

36
00:04:07.520 --> 00:04:16.170
Marlene Marchena: My background is about, optimization, forecasting, and… And decision support.

37
00:04:16.430 --> 00:04:18.890
Marlene Marchena: I work with supply chains.

38
00:04:19.980 --> 00:04:25.110
Marlene Marchena: And most of my examples of these presentations are going to be with

39
00:04:25.250 --> 00:04:30.080
Marlene Marchena: supply chain to… related, but don't worry, you don't need…

40
00:04:30.720 --> 00:04:33.500
Marlene Marchena: To know nothing about the supply chains.

41
00:04:35.540 --> 00:04:40.520
Marlene Marchena: Okay, well, I think… We gong.

42
00:04:40.960 --> 00:04:47.900
Marlene Marchena: One more thing, and… In this presentation, I'm not going to focus

43
00:04:48.040 --> 00:04:58.450
Marlene Marchena: It's not going to be a tutorial about Hypothesis library, because I think you… you can pick up very quickly how to use the tool.

44
00:04:58.860 --> 00:05:05.300
Marlene Marchena: I think the most… Hard part is no… it's not how… how you use the tool.

45
00:05:05.740 --> 00:05:10.090
Marlene Marchena: The most difficult part is How do you define?

46
00:05:10.230 --> 00:05:11.460
Marlene Marchena: Properties?

47
00:05:11.740 --> 00:05:22.440
Marlene Marchena: That hole, that shun hole, for… for all… for… different inputs.

48
00:05:22.620 --> 00:05:25.260
Marlene Marchena: Different kind of inputs, valid inputs.

49
00:05:26.150 --> 00:05:27.290
Marlene Marchena: Okay.

50
00:05:27.850 --> 00:05:35.139
Marlene Marchena: I'm going to explain very quickly what Hypothesis is. Well, Hypothesis is a Python library.

51
00:05:35.420 --> 00:05:37.830
Marlene Marchena: For property-based testing.

52
00:05:38.420 --> 00:05:44.320
Marlene Marchena: The main idea is that instead of Testing particular examples.

53
00:05:45.540 --> 00:05:47.440
Marlene Marchena: You're going to… you move.

54
00:05:48.160 --> 00:05:50.390
Marlene Marchena: to test properties.

55
00:05:50.880 --> 00:05:54.830
Marlene Marchena: That should hold for… For a valid input.

56
00:05:55.210 --> 00:06:04.800
Marlene Marchena: And what it's going to do, hypothesis is going to generate… Several different inputs, valid inputs.

57
00:06:05.040 --> 00:06:08.810
Marlene Marchena: And it's… it's going to try to… Find.

58
00:06:09.200 --> 00:06:14.560
Marlene Marchena: contrary samples that… But it's going to braid your…

59
00:06:15.240 --> 00:06:19.840
Marlene Marchena: Your report, this is your property. That's the main idea.

60
00:06:21.560 --> 00:06:23.890
Marlene Marchena: Okay… Whoa.

61
00:06:27.500 --> 00:06:36.019
Marlene Marchena: We'll… I'm going to start with my… First… Slight… Oh, here, here.

62
00:06:36.530 --> 00:06:37.580
Marlene Marchena: Okay.

63
00:06:38.340 --> 00:06:41.900
Marlene Marchena: Why now? The question is, why…

64
00:06:42.880 --> 00:06:48.870
Marlene Marchena: Why we can think about hypotheses in… in 2026.

65
00:06:49.270 --> 00:06:51.010
Marlene Marchena: It's irrelevant.

66
00:06:51.740 --> 00:06:54.220
Marlene Marchena: Well, I think it's, he's… he's…

67
00:06:54.600 --> 00:07:00.169
Marlene Marchena: It's more relevant than before, because code is writing very fast.

68
00:07:00.530 --> 00:07:03.640
Marlene Marchena: people using AI agents.

69
00:07:05.430 --> 00:07:06.540
Marlene Marchena: Also.

70
00:07:08.760 --> 00:07:16.439
Marlene Marchena: And most important, And the tests are writing usually by the same outer.

71
00:07:17.210 --> 00:07:19.569
Marlene Marchena: With the same blinded spots.

72
00:07:21.760 --> 00:07:27.579
Marlene Marchena: And… But the question that doesn't get faster is…

73
00:07:28.310 --> 00:07:32.080
Marlene Marchena: What is this code is supposed to guarantee?

74
00:07:37.750 --> 00:07:45.600
Marlene Marchena: I'm going to just mention… That in 2025, And there is a paper.

75
00:07:46.290 --> 00:07:50.290
Marlene Marchena: About… Agentic properties.

76
00:07:50.630 --> 00:07:51.649
Marlene Marchena: I can see.

77
00:07:52.860 --> 00:08:00.560
Marlene Marchena: Is… This paper actually proves use it.

78
00:08:00.970 --> 00:08:02.299
Marlene Marchena: a quote?

79
00:08:02.730 --> 00:08:07.700
Marlene Marchena: And… Prove that they use it hypotheses.

80
00:08:07.960 --> 00:08:13.170
Marlene Marchena: to test 100 popular Python libraries.

81
00:08:13.710 --> 00:08:21.750
Marlene Marchena: And they discover… that, more… I can't read this.

82
00:08:21.960 --> 00:08:26.300
Marlene Marchena: more than… 56 valid baths.

83
00:08:26.890 --> 00:08:29.900
Marlene Marchena: So, just, just to say… That's…

84
00:08:31.850 --> 00:08:39.199
Marlene Marchena: 56% valid bugs, and they reported 32% to the… to the developers.

85
00:08:39.909 --> 00:08:48.629
Gabor Szabo: Sorry, sorry to interrupt, but does that mean that actually, the AI used hypothesis… the hypothesis…

86
00:08:48.630 --> 00:08:49.410
Marlene Marchena: Yes.

87
00:08:49.410 --> 00:08:52.090
Gabor Szabo: And then that's how it found the bugs.

88
00:08:52.090 --> 00:09:01.059
Marlene Marchena: Exactly. Actually, they… what the experiment was, they used a hypothesis, the edges, they scan the documentation.

89
00:09:01.360 --> 00:09:05.929
Marlene Marchena: Ambassador, under the documentation, they proposed,

90
00:09:06.110 --> 00:09:11.379
Marlene Marchena: Properties, and they tested those properties with hypotheses.

91
00:09:12.190 --> 00:09:15.740
Marlene Marchena: on those 100 Python libraries.

92
00:09:16.230 --> 00:09:16.820
Gabor Szabo: Yeah.

93
00:09:16.820 --> 00:09:22.070
Marlene Marchena: So, so just to mention that, actually is… Is…

94
00:09:22.520 --> 00:09:29.960
Marlene Marchena: this library is really… is used. It's very… Actually.

95
00:09:30.340 --> 00:09:31.550
Gabor Szabo: And then…

96
00:09:31.550 --> 00:09:34.630
Marlene Marchena: I'm not going to focus on AI.

97
00:09:35.330 --> 00:09:39.830
Marlene Marchena: As to mention that They… they use hypotheses.

98
00:09:39.970 --> 00:09:44.390
Marlene Marchena: You have the reference there, you can check the paper.

99
00:09:45.310 --> 00:09:46.180
Gabor Szabo: Okay.

100
00:09:46.180 --> 00:09:47.100
Marlene Marchena: Okay.

101
00:09:48.740 --> 00:09:49.800
Marlene Marchena: Okay.

102
00:09:51.140 --> 00:09:54.000
Marlene Marchena: What a failing property can we build?

103
00:09:54.250 --> 00:10:00.359
Marlene Marchena: So… As, as a… well.

104
00:10:00.640 --> 00:10:05.429
Marlene Marchena: Writing properties make our assumptions explicit.

105
00:10:05.960 --> 00:10:08.910
Marlene Marchena: Hypothesis is going to search.

106
00:10:09.230 --> 00:10:11.320
Marlene Marchena: For, contrary samples.

107
00:10:13.540 --> 00:10:19.260
Marlene Marchena: It's going to generate different inputs, valid inputs.

108
00:10:19.890 --> 00:10:26.940
Marlene Marchena: And Hypothesis is going to test those high inputs and find

109
00:10:27.770 --> 00:10:31.320
Marlene Marchena: The word, the test fails.

110
00:10:31.630 --> 00:10:36.259
Marlene Marchena: And show you exactly this example.

111
00:10:38.760 --> 00:10:44.120
Marlene Marchena: And this failing can show you a Bach, a Bach implementation.

112
00:10:44.390 --> 00:10:49.539
Marlene Marchena: But, also, that, one assumption is wrong.

113
00:10:50.020 --> 00:10:51.710
Marlene Marchena: A missing condition?

114
00:10:52.840 --> 00:10:55.500
Marlene Marchena: Rules that contradict each other.

115
00:10:55.730 --> 00:10:59.429
Marlene Marchena: Or even the model, Doesn't match reality.

116
00:10:59.790 --> 00:11:04.659
Marlene Marchena: So, it's… it's interesting because it's not going just to…

117
00:11:06.060 --> 00:11:12.820
Marlene Marchena: Find errors in the code, but it's going to challenge Your… your assumptions.

118
00:11:13.220 --> 00:11:18.929
Marlene Marchena: What the… you expect that your god should do?

119
00:11:20.570 --> 00:11:27.599
Marlene Marchena: So, as I say, a failing error… a failing test is not always a programming error. It can be evidenced.

120
00:11:27.910 --> 00:11:30.190
Marlene Marchena: That we misunderstood the problem.

121
00:11:31.080 --> 00:11:32.070
Marlene Marchena: Okay.

122
00:11:33.620 --> 00:11:38.200
Marlene Marchena: That is why, I think, considering what this is a very, very interesting task.

123
00:11:40.310 --> 00:11:44.390
Marlene Marchena: I'm going to present two examples, just to illustrate the…

124
00:11:46.230 --> 00:11:50.229
Marlene Marchena: It illustrate the use of the library.

125
00:11:50.850 --> 00:11:57.010
Marlene Marchena: Okay, I have a shop, a shop that needs items.

126
00:11:58.090 --> 00:12:02.910
Marlene Marchena: A supplier only ships whole bosses?

127
00:12:03.250 --> 00:12:07.340
Marlene Marchena: And they asked for a minimum

128
00:12:07.490 --> 00:12:09.179
Marlene Marchena: quantity per order.

129
00:12:09.590 --> 00:12:10.520
Marlene Marchena: Okay.

130
00:12:10.640 --> 00:12:15.290
Marlene Marchena: I consider, the quantity units, in this case, yogurt.

131
00:12:15.400 --> 00:12:16.930
Marlene Marchena: Hmm, a bottle?

132
00:12:18.560 --> 00:12:23.670
Marlene Marchena: And the parameters are going to be a need, You need the shop's needs.

133
00:12:23.840 --> 00:12:25.720
Marlene Marchena: Sample 13.

134
00:12:26.730 --> 00:12:28.400
Marlene Marchena: A units per box.

135
00:12:28.620 --> 00:12:31.849
Marlene Marchena: the units that Kindly fill the box.

136
00:12:32.320 --> 00:12:33.990
Marlene Marchena: For example, of seats.

137
00:12:34.190 --> 00:12:39.289
Marlene Marchena: About a seat, or a pack of seats yogurt.

138
00:12:40.060 --> 00:12:41.250
Marlene Marchena: A minimum.

139
00:12:43.740 --> 00:12:46.219
Marlene Marchena: A minimum that the supplier accepts.

140
00:12:46.470 --> 00:12:54.020
Marlene Marchena: per order. For example, the supplier only accepts 12 to buckets.

141
00:12:54.700 --> 00:12:55.720
Marlene Marchena: Two bucks.

142
00:12:57.280 --> 00:13:00.939
Marlene Marchena: And the result is the units, to order.

143
00:13:01.190 --> 00:13:07.870
Marlene Marchena: Er… Respecting the packaging constraints, of course.

144
00:13:09.910 --> 00:13:13.110
Marlene Marchena: The function is going to serve,

145
00:13:14.340 --> 00:13:20.370
Marlene Marchena: the boat size and the minimum the supplier requires. That's the idea.

146
00:13:23.300 --> 00:13:24.790
Marlene Marchena: Here's the function.

147
00:13:26.430 --> 00:13:30.490
Marlene Marchena: I'm going to define, a round order.

148
00:13:30.830 --> 00:13:36.899
Marlene Marchena: with… These parameters, needs, Units per box, and minimum.

149
00:13:37.920 --> 00:13:44.369
Marlene Marchena: If… the shop. If I don't need nothing, nothing is ordered.

150
00:13:44.810 --> 00:13:45.770
Marlene Marchena: Okay?

151
00:13:46.180 --> 00:13:50.329
Marlene Marchena: I'm going to round up For whole boxes.

152
00:13:50.980 --> 00:13:52.979
Marlene Marchena: Yeah, I'm going to order.

153
00:13:53.510 --> 00:13:56.280
Marlene Marchena: Ed… the maximum?

154
00:13:56.450 --> 00:14:00.439
Marlene Marchena: Between the order, And the minimum.

155
00:14:01.500 --> 00:14:02.739
Marlene Marchena: from the supplier.

156
00:14:03.100 --> 00:14:05.590
Marlene Marchena: That's a simple, simple function.

157
00:14:06.920 --> 00:14:09.860
Marlene Marchena: I'm going to ask you… if…

158
00:14:10.060 --> 00:14:13.149
Marlene Marchena: Do you think this function is correct?

159
00:14:17.350 --> 00:14:19.230
Marlene Marchena: It looks correct.

160
00:14:19.840 --> 00:14:20.790
Marlene Marchena: Okay.

161
00:14:22.920 --> 00:14:26.560
Marlene Marchena: How we will test if this function is correct.

162
00:14:26.820 --> 00:14:28.599
Marlene Marchena: We will usually do.

163
00:14:30.230 --> 00:14:31.390
Marlene Marchena: Simple.

164
00:14:32.030 --> 00:14:33.280
Marlene Marchena: by this.

165
00:14:33.280 --> 00:14:38.919
Gabor Szabo: Well, I would also… I would say that there's no type checking there, really.

166
00:14:39.090 --> 00:14:40.240
Marlene Marchena: No, no what?

167
00:14:40.240 --> 00:14:45.560
Gabor Szabo: Like, no… I mean, the user could pass in a floating point number.

168
00:14:49.500 --> 00:14:50.829
Marlene Marchena: We'll see.

169
00:14:50.870 --> 00:14:51.810
Gabor Szabo: Okay.

170
00:14:52.030 --> 00:14:53.780
Marlene Marchena: Okay, for example.

171
00:14:53.880 --> 00:15:05.390
Marlene Marchena: what we… We do, traditionally, we use… just… Simple examples. We put inputs.

172
00:15:06.040 --> 00:15:14.210
Marlene Marchena: We fix what we expect. For example, if the need if… if I need phi, units.

173
00:15:15.160 --> 00:15:19.339
Marlene Marchena: And I have 6 units per box. I will order seats.

174
00:15:19.630 --> 00:15:21.499
Marlene Marchena: If I need 13.

175
00:15:21.910 --> 00:15:23.810
Marlene Marchena: I will order 18.

176
00:15:25.240 --> 00:15:32.840
Marlene Marchena: if I have a constraint of the supplier of 12 units, I need 3.

177
00:15:34.360 --> 00:15:39.259
Marlene Marchena: And, and the minimum is 12, I will order 12.

178
00:15:41.410 --> 00:15:44.499
Marlene Marchena: I don't need… I don't need nothing, nothing is ordered.

179
00:15:45.320 --> 00:15:51.730
Marlene Marchena: Okay, I have created 4 tests, I run the test, and all 4 pass.

180
00:15:51.920 --> 00:15:52.660
Marlene Marchena: bus.

181
00:15:57.770 --> 00:16:01.629
Marlene Marchena: Okay, everything looks correct until now.

182
00:16:01.800 --> 00:16:06.000
Marlene Marchena: Now, I'm going to use hypotheses.

183
00:16:06.210 --> 00:16:08.549
Marlene Marchena: I'm going to do a different question.

184
00:16:12.080 --> 00:16:19.760
Marlene Marchena: Not what is the answer for this input, but instead, what must be true for every input.

185
00:16:20.290 --> 00:16:28.240
Marlene Marchena: For example, I'm going to define some properties, I defined, for example, Never below the need.

186
00:16:29.720 --> 00:16:31.569
Marlene Marchena: Never below the minimum.

187
00:16:32.120 --> 00:16:33.990
Marlene Marchena: Always hold boxes.

188
00:16:34.610 --> 00:16:37.479
Marlene Marchena: Nothing needed, nothing in order.

189
00:16:38.180 --> 00:16:41.680
Marlene Marchena: Needing more never means ordering less.

190
00:16:42.430 --> 00:16:48.030
Marlene Marchena: An order that already meets the constraints stays unchanged.

191
00:16:49.200 --> 00:16:54.060
Marlene Marchena: I define seats rules. I'm going to test just well.

192
00:16:54.340 --> 00:16:55.610
Marlene Marchena: Number 3.

193
00:16:56.210 --> 00:16:58.430
Marlene Marchena: Always hold watches.

194
00:17:00.140 --> 00:17:02.360
Marlene Marchena: Just as an illustration.

195
00:17:04.619 --> 00:17:05.630
Marlene Marchena: Okay.

196
00:17:06.410 --> 00:17:08.489
Marlene Marchena: I'm going to use hypothesis.

197
00:17:08.930 --> 00:17:12.709
Marlene Marchena: I call the function, the library, sorry.

198
00:17:13.670 --> 00:17:18.789
Marlene Marchena: I import given and strategies as ST.

199
00:17:21.010 --> 00:17:22.700
Marlene Marchena: I'm going to test.

200
00:17:23.079 --> 00:17:24.010
Marlene Marchena: this.

201
00:17:25.369 --> 00:17:26.949
Marlene Marchena: Always hold boxes.

202
00:17:27.640 --> 00:17:30.429
Marlene Marchena: I need… I have the need, units, and minimum.

203
00:17:30.840 --> 00:17:34.020
Marlene Marchena: I'm going to define here in… in given.

204
00:17:34.700 --> 00:17:41.670
Marlene Marchena: All the valid inputs I'm going to require, for example, the need?

205
00:17:41.960 --> 00:17:44.549
Marlene Marchena: 1 to 1000?

206
00:17:45.370 --> 00:17:47.689
Marlene Marchena: Units per box? Per box?

207
00:17:47.850 --> 00:17:49.449
Marlene Marchena: 1, 2, 50?

208
00:17:50.880 --> 00:17:52.250
Marlene Marchena: And a minimum.

209
00:17:52.510 --> 00:17:54.520
Marlene Marchena: Until 200.

210
00:17:54.840 --> 00:17:57.780
Marlene Marchena: What is the hypothesis going to do?

211
00:17:58.080 --> 00:18:05.359
Marlene Marchena: It's going to run this… This, this assert, with cheese.

212
00:18:05.940 --> 00:18:07.389
Marlene Marchena: Wrong order.

213
00:18:08.490 --> 00:18:09.900
Marlene Marchena: Needs to fit.

214
00:18:10.090 --> 00:18:13.909
Marlene Marchena: the… the bot's constraint.

215
00:18:14.320 --> 00:18:19.030
Marlene Marchena: equals zero. It's going to be… needs to be whole boxes.

216
00:18:19.200 --> 00:18:20.040
Marlene Marchena: Okay.

217
00:18:21.490 --> 00:18:22.580
Marlene Marchena: Okay.

218
00:18:23.410 --> 00:18:26.749
Marlene Marchena: Given is going to generate the input.

219
00:18:27.450 --> 00:18:33.110
Marlene Marchena: Strategies described into the space with one hypotheses to explore.

220
00:18:34.530 --> 00:18:37.510
Marlene Marchena: And the section is the rule.

221
00:18:37.960 --> 00:18:38.890
Marlene Marchena: Okay.

222
00:18:39.790 --> 00:18:43.949
Marlene Marchena: No, it's not a value, it's what we are… It's a rule.

223
00:18:45.110 --> 00:18:47.619
Marlene Marchena: Still, it's a plain pytase.

224
00:18:48.070 --> 00:18:49.000
Marlene Marchena: Okay.

225
00:18:50.200 --> 00:18:52.320
Marlene Marchena: I'm going to round this.

226
00:18:55.460 --> 00:18:57.610
Marlene Marchena: Test with PyTest.

227
00:18:59.440 --> 00:19:02.379
Marlene Marchena: My hypothesis is going to give me this error.

228
00:19:02.780 --> 00:19:03.730
Marlene Marchena: Okay.

229
00:19:04.040 --> 00:19:10.739
Marlene Marchena: It's going to tell me that for this combination, The test fails.

230
00:19:11.960 --> 00:19:15.010
Marlene Marchena: I'm going to have a box of 2 units.

231
00:19:15.270 --> 00:19:17.249
Marlene Marchena: A minimum of 3 units.

232
00:19:17.650 --> 00:19:19.109
Marlene Marchena: And a need of one.

233
00:19:19.520 --> 00:19:20.500
Marlene Marchena: Oh.

234
00:19:20.880 --> 00:19:27.470
Marlene Marchena: The order is going to be 3 units, which is not a whole box, it's one and a half.

235
00:19:29.420 --> 00:19:30.660
Marlene Marchena: OK.

236
00:19:31.660 --> 00:19:40.760
Marlene Marchena: So, the idea… Why… why nobody wrote this test?

237
00:19:41.520 --> 00:19:50.270
Marlene Marchena: because… Everybody… Use a minimum that is already a whole number of boxes.

238
00:19:50.440 --> 00:19:57.430
Marlene Marchena: In general, they use… Oh, whole numbers of boxes?

239
00:19:58.420 --> 00:20:00.010
Marlene Marchena: to both cells.

240
00:20:00.150 --> 00:20:02.190
Marlene Marchena: Of 12, for example?

241
00:20:03.050 --> 00:20:05.869
Marlene Marchena: The Bach needs two rules to disagree.

242
00:20:06.650 --> 00:20:10.389
Marlene Marchena: The minimum is not a whole… a whole number of boxes.

243
00:20:13.140 --> 00:20:17.699
Marlene Marchena: But… In real cases, It happens.

244
00:20:18.100 --> 00:20:23.300
Marlene Marchena: that… We… we could have this kind of…

245
00:20:25.270 --> 00:20:28.780
Marlene Marchena: Minimum that is not a whole… Oh.

246
00:20:28.880 --> 00:20:32.040
Marlene Marchena: A whole number of… books.

247
00:20:32.510 --> 00:20:37.530
Marlene Marchena: For example, C3 units with boxes of… 16.

248
00:20:38.780 --> 00:20:40.250
Marlene Marchena: Just to illustrate.

249
00:20:42.580 --> 00:20:50.370
Marlene Marchena: One important property of hypotheses is that hypotheses It's going to give you

250
00:20:50.810 --> 00:20:54.550
Marlene Marchena: The simple… a simple contrary example.

251
00:20:54.730 --> 00:20:57.119
Marlene Marchena: That describes the era.

252
00:20:57.640 --> 00:21:03.939
Marlene Marchena: is… So simple that you can see the problem, In a first glance.

253
00:21:04.730 --> 00:21:12.330
Marlene Marchena: So, for example, Maybe the combination is… is more… Messy.

254
00:21:12.780 --> 00:21:18.460
Marlene Marchena: That hypothesis is going to generate many inputs, Check the property.

255
00:21:18.820 --> 00:21:23.510
Marlene Marchena: And give me… is going to give me the smallest a contraderexample.

256
00:21:25.360 --> 00:21:26.790
Marlene Marchena: 1, 2, 3.

257
00:21:29.610 --> 00:21:39.910
Gabor Szabo: Sorry, does it know that it's the same problem? I mean, there are big numbers and small numbers resulting in some problem, in some error.

258
00:21:40.330 --> 00:21:47.550
Gabor Szabo: But, maybe they are actually two different bugs, with the big numbers and the…

259
00:21:48.210 --> 00:21:54.329
Marlene Marchena: You know, in general, in general, what is the library is going to give you is,

260
00:21:55.520 --> 00:22:01.889
Marlene Marchena: It's the smallest contrerexample, but it still describes the same failure.

261
00:22:05.500 --> 00:22:08.619
Gabor Szabo: Well, the same assertion fails, but maybe it's a different…

262
00:22:09.740 --> 00:22:17.359
Gabor Szabo: Oh, okay, maybe, yeah. I think that it might be… it could be also a different bug. It fails the same assertion.

263
00:22:17.650 --> 00:22:18.930
Gabor Szabo: The same assert.

264
00:22:19.500 --> 00:22:21.159
Gabor Szabo: But,

265
00:22:22.110 --> 00:22:33.299
Gabor Szabo: But then I guess it could… once you fix this one, and you run… rerun, then it will find… and if the other one is still there, then it will find now the bigger one as well.

266
00:22:34.210 --> 00:22:37.709
Marlene Marchena: Yes, but maybe it will be a different kind of hero.

267
00:22:38.160 --> 00:22:39.620
Gabor Szabo: Yeah. Okay.

268
00:22:42.330 --> 00:22:43.210
Marlene Marchena: Okay.

269
00:22:44.470 --> 00:22:47.900
Marlene Marchena: So, we saw that we had a problem.

270
00:22:48.140 --> 00:22:51.160
Marlene Marchena: This is our original function.

271
00:22:51.530 --> 00:22:53.500
Marlene Marchena: We have defined this one.

272
00:22:54.010 --> 00:22:54.970
Marlene Marchena: Okay.

273
00:22:55.320 --> 00:23:05.550
Marlene Marchena: Actually, the solution is very simple. We have made an error, We have done the… We have applied

274
00:23:05.800 --> 00:23:11.140
Marlene Marchena: The maximum between the… the need Under minimo.

275
00:23:11.670 --> 00:23:23.500
Marlene Marchena: At the end And when… After we… we have, doing the… the…

276
00:23:24.230 --> 00:23:28.950
Marlene Marchena: We… we matched the… the whole boxes, so we just invert it.

277
00:23:29.420 --> 00:23:37.510
Marlene Marchena: we first… choose the maximum between the need and the minimum, then we…

278
00:23:38.170 --> 00:23:49.020
Marlene Marchena: We roomed for… to have, whole boxes, and then after that, we'll do the… the… the… calculate the…

279
00:23:49.250 --> 00:23:50.800
Marlene Marchena: The number of units.

280
00:23:52.170 --> 00:23:58.799
Marlene Marchena: In the first example… in the first function, the… The answer was 3.

281
00:23:59.040 --> 00:24:00.679
Marlene Marchena: One and a half boxes.

282
00:24:01.140 --> 00:24:06.560
Marlene Marchena: And in the second, The answer is for… Two whole boxes.

283
00:24:08.660 --> 00:24:11.309
Marlene Marchena: I think… I hope it's clear.

284
00:24:12.570 --> 00:24:15.309
Gabor Szabo: Yeah, yeah, I have one comment, sorry,

285
00:24:15.310 --> 00:24:15.870
Marlene Marchena: Yes.

286
00:24:16.250 --> 00:24:24.820
Gabor Szabo: I'm just here the representative of all the people who are here, asking, questions, or… So…

287
00:24:25.170 --> 00:24:39.750
Gabor Szabo: you… I mean, this code allows that the… and you mentioned that this is sort of… was the problem also, I think, if I understood correctly, is that the minimum amount that the supplier is ready to supply

288
00:24:39.990 --> 00:24:46.160
Gabor Szabo: It's not necessarily a multiplication of the number of units in the box.

289
00:24:46.500 --> 00:24:47.640
Marlene Marchena: Yes, that's…

290
00:24:47.640 --> 00:24:51.450
Gabor Szabo: But that doesn't sound… like…

291
00:24:53.210 --> 00:24:54.130
Marlene Marchena: Correct.

292
00:24:54.290 --> 00:24:58.260
Gabor Szabo: Logical, yeah. Is this a real-world case?

293
00:24:58.700 --> 00:25:08.949
Gabor Szabo: Can it be a real-world case that the supplier says, okay, I have boxes of 6, but I'm only minimum 13? I mean, that's just a…

294
00:25:09.100 --> 00:25:12.989
Gabor Szabo: that just means the minimum 18, right? In reality.

295
00:25:12.990 --> 00:25:16.730
Marlene Marchena: Yes, yes. But that, that is, that is why?

296
00:25:19.100 --> 00:25:20.560
Marlene Marchena: I… n…

297
00:25:21.030 --> 00:25:31.249
Marlene Marchena: this error passes, because I was thinking that the minimum should be a multiple of the unit of the package.

298
00:25:31.540 --> 00:25:36.790
Marlene Marchena: But in reality, for maybe a typo error.

299
00:25:37.470 --> 00:25:44.110
Marlene Marchena: Or… Anything, or something that the packaging have changed.

300
00:25:45.230 --> 00:25:50.200
Marlene Marchena: Numbers continue to be the same.

301
00:25:50.550 --> 00:25:57.230
Marlene Marchena: they've… the systems are… are… they're WMS, or… ERP.

302
00:25:57.480 --> 00:26:14.169
Marlene Marchena: remains the same. And when I create a function, am I expecting that the minimum is a multiple of the packaging's constraint, actually is not the case. It comes something that breaks the code.

303
00:26:14.660 --> 00:26:19.020
Marlene Marchena: I'm putting this example because I encounter these kind of problems.

304
00:26:20.060 --> 00:26:35.880
Gabor Szabo: Yeah, I mean, I thought that it would be logical to have the minimum as the number of boxes, not the number of units. If the supplier is ready to supply just boxes, and not partial boxes, then sort of that should be…

305
00:26:36.870 --> 00:26:41.990
Marlene Marchena: Yes, yes, but it's… It's complicated, they…

306
00:26:41.990 --> 00:26:43.660
Gabor Szabo: So it's more complicated than, yeah.

307
00:26:43.660 --> 00:26:51.470
Marlene Marchena: Yes, because, because, sometimes they, they buy in one…

308
00:26:52.990 --> 00:27:03.399
Marlene Marchena: in one packaging format, and they sell in another. This sometimes is… It's… unity is better.

309
00:27:05.030 --> 00:27:09.370
dn: Yeah. It can be… it can be very confusing, and

310
00:27:09.540 --> 00:27:20.700
dn: One of my first, jobs after university, was… Working with a wholesale organization.

311
00:27:20.940 --> 00:27:27.460
dn: And, they… they were building a new stock control system on an IBM mainframe.

312
00:27:27.810 --> 00:27:41.460
dn: Probably gives you an idea of how many years ago. And, when things stopped working on the old system, their instant reaction was, rather than spending time on maintenance, why don't we just take that feature out.

313
00:27:41.630 --> 00:27:42.580
dn: And…

314
00:27:42.920 --> 00:27:51.170
dn: the new system will take over soon. And you've probably heard that story before as well. The soon becomes quite a long time.

315
00:27:51.640 --> 00:27:58.210
dn: Anyway, one day they decided that things were starting to get out of hand in the warehouse, and

316
00:27:58.560 --> 00:28:05.660
dn: They realized that they had taken out exactly these conversations, these, calculations.

317
00:28:06.000 --> 00:28:14.949
dn: That, the purchasing agents had no idea of the minimum order quantity or the number of units in a box.

318
00:28:15.870 --> 00:28:26.129
dn: And Gabor, this is a complication. So, for example, you and I would consider that we only need one toothbrush at a time.

319
00:28:26.790 --> 00:28:31.359
dn: And you can go to the supermarket and buy one toothbrush at a time.

320
00:28:31.690 --> 00:28:39.019
dn: But the supermarket probably has a small box with a dozen or more toothbrushes sitting in that small box.

321
00:28:39.210 --> 00:28:40.269
dn: On the shelf.

322
00:28:40.910 --> 00:28:48.509
dn: However, they don't buy it by that small box. They buy it in a carton, which contains a whole number of these small boxes.

323
00:28:48.540 --> 00:29:05.869
dn: So now you have 3 different quantities. You have the quantity which I can hold in my hand, you have the quantity, which is probably sitting on the shelf, although there's probably a couple of them, and you have this carton that is transferred by the truck

324
00:29:05.960 --> 00:29:07.950
dn: From the wholesaler to the store.

325
00:29:08.240 --> 00:29:18.400
dn: Anyway, the funny story about all of that was, they came to me one day and said, we've got this problem, we seem to have lost control, can you put this feature back in the old system?

326
00:29:18.740 --> 00:29:27.160
dn: And so I put it back in, and we proceeded to do a stock check, and we got the system up and running. And then I did a quick analysis.

327
00:29:27.340 --> 00:29:40.629
dn: And, Marlene, we had enough toothbrushes for every man, woman, and child in the country to have a new toothbrush every day for almost 3 years.

328
00:29:40.790 --> 00:29:50.939
dn: Every day, a new toothbrush for 3 years, because they had been ordering, thinking of the smaller quantity box.

329
00:29:51.580 --> 00:29:55.180
dn: Whereas the supplier was supplying the large carton.

330
00:29:56.780 --> 00:30:00.500
dn: So there you go, Gabor. Anyway, there's a crazy.

331
00:30:00.500 --> 00:30:00.860
Marlene Marchena: story.

332
00:30:00.860 --> 00:30:04.120
dn: But, believe it or not, it was true.

333
00:30:04.120 --> 00:30:09.830
Marlene Marchena: Yes, yes, it's true. Packaging is very, very confusing and complicated. Too…

334
00:30:09.830 --> 00:30:10.590
Gabor Szabo: Yeah.

335
00:30:10.590 --> 00:30:14.760
Marlene Marchena: To model this kind of thing, it's, it's, it's not easy.

336
00:30:15.320 --> 00:30:19.330
Gabor Szabo: Yeah, there is another comment here, sorry, I'm going to read that out.

337
00:30:19.330 --> 00:30:19.760
Marlene Marchena: Yes.

338
00:30:19.760 --> 00:30:28.770
Gabor Szabo: Based on your example, seems like this might be a good tool for checking for promo-slash-discount stacking rules.

339
00:30:31.940 --> 00:30:34.040
Marlene Marchena: Yeah, maybe.

340
00:30:34.210 --> 00:30:42.000
Marlene Marchena: But it is… this… actually, this, this, this function is just to… to show hypotheses.

341
00:30:43.450 --> 00:30:47.550
dn: Yeah, I think… I think that that idea is correct.

342
00:30:47.660 --> 00:30:50.899
dn: it… and Gabor, coming back to your point.

343
00:30:51.400 --> 00:31:02.360
dn: When this data is collected and put into the database is a good time to check the relationship between these different units or different quantities.

344
00:31:03.350 --> 00:31:08.880
dn: That way you don't have to check it when an order is being placed.

345
00:31:09.780 --> 00:31:26.470
dn: or when you've reached a minimum figure and you want to place a restocking order. That's not the time to check how many units are in each box, really. That should already be put into the database as a unit, which was your point.

346
00:31:26.640 --> 00:31:37.420
dn: That if the supplier only supplies in round 100s, we shouldn't try to place an order for 50, and we shouldn't try to place an order for 101.

347
00:31:38.280 --> 00:31:43.969
dn: But, you know, we are… round order, we are placing an order.

348
00:31:44.490 --> 00:31:59.350
dn: As opposed to setting up that rule, that business rule, which should be implemented at the database level, and when we first start stocking the item, or when there's this promotion coming through.

349
00:31:59.610 --> 00:32:05.929
dn: So… Anyway, that's my comment. If I may ask a question.

350
00:32:06.450 --> 00:32:14.480
dn: What is the advantage of using Hypothesis as opposed to using PyTest's parameterization features?

351
00:32:15.380 --> 00:32:16.670
dn: Marlene?

352
00:32:19.150 --> 00:32:21.670
Marlene Marchena: Parametry… what…

353
00:32:21.990 --> 00:32:23.370
dn: Amaterisation.

354
00:32:26.090 --> 00:32:29.400
Marlene Marchena: I don't understand parameterial features.

355
00:32:31.240 --> 00:32:32.650
Gabor Szabo: premature.

356
00:32:32.650 --> 00:32:34.080
dn: I just… sorry.

357
00:32:34.080 --> 00:32:41.850
Gabor Szabo: I think I can answer the question. With parameterization, you are the person defining the values.

358
00:32:42.020 --> 00:32:47.629
Gabor Szabo: With this, with hypothesis, you define the range

359
00:32:47.790 --> 00:32:50.639
Gabor Szabo: But it picks the right numbers.

360
00:32:52.820 --> 00:32:54.489
Marlene Marchena: It depicts the…

361
00:32:54.490 --> 00:32:56.419
Gabor Szabo: The numbers, the actual values.

362
00:32:56.630 --> 00:32:58.420
Gabor Szabo: That it is going to check.

363
00:33:00.670 --> 00:33:01.690
Marlene Marchena: Ugh.

364
00:33:02.440 --> 00:33:13.140
dn: So, if you go back to a previous slide, please, Marlene, where you show us the instruction to hypothesis, no…

365
00:33:14.200 --> 00:33:19.410
dn: Next one. There we go. So you've got the at-given instruction, Whoops.

366
00:33:19.950 --> 00:33:20.760
Marlene Marchena: This one?

367
00:33:22.420 --> 00:33:25.100
dn: No, the one where the actual hypothesis,

368
00:33:25.100 --> 00:33:25.520
Marlene Marchena: This one?

369
00:33:25.520 --> 00:33:33.560
dn: Decorator. Yep, please, thank you. So, Gabor, what you're saying is there, the first line, need…

370
00:33:33.860 --> 00:33:38.019
dn: Is going to be a value in the range of 1 to 1,000.

371
00:33:38.270 --> 00:33:43.080
dn: But it's not going to test all 1,000 different values.

372
00:33:45.470 --> 00:33:46.860
dn: Is that your point, Gabor?

373
00:33:46.860 --> 00:33:49.100
Gabor Szabo: That's… that is my understanding, yes.

374
00:33:49.410 --> 00:33:58.080
dn: Yeah. Whereas if you use parameterization and coded an equivalent way of doing that, it would test 1,000 values.

375
00:34:00.010 --> 00:34:01.710
Marlene Marchena: Okay, hi.

376
00:34:03.400 --> 00:34:03.940
dn: Hmm.

377
00:34:04.380 --> 00:34:08.870
dn: That's the answer to the question. Thank you.

378
00:34:13.070 --> 00:34:14.110
Marlene Marchena: Okay.

379
00:34:15.650 --> 00:34:17.099
Marlene Marchena: Any more questions?

380
00:34:19.130 --> 00:34:21.230
Marlene Marchena: Can I move on?

381
00:34:21.239 --> 00:34:22.679
Gabor Szabo: Go on, go on.

382
00:34:24.969 --> 00:34:26.659
Gabor Szabo: Sorry for the disturbance.

383
00:34:27.760 --> 00:34:29.690
Marlene Marchena: No, no, no, it's okay.

384
00:34:33.820 --> 00:34:34.830
Marlene Marchena: Okay.

385
00:34:36.290 --> 00:34:43.495
Marlene Marchena: We fixed the function, and we are going to keep this…

386
00:34:44.920 --> 00:34:50.749
Marlene Marchena: this error, forever. We can use example here.

387
00:34:50.949 --> 00:34:51.939
Marlene Marchena: the need?

388
00:34:52.550 --> 00:34:59.700
Marlene Marchena: And every time that we run the test, it's going to consider this These failing examples.

389
00:35:02.110 --> 00:35:03.330
Marlene Marchena: Okay.

390
00:35:04.120 --> 00:35:06.860
Marlene Marchena: I'm going to present a second example.

391
00:35:07.690 --> 00:35:11.780
Marlene Marchena: is… Related with a split-un amount.

392
00:35:12.850 --> 00:35:16.650
Marlene Marchena: Okay, consider we have a delivery fee, a discount.

393
00:35:17.320 --> 00:35:22.109
Marlene Marchena: We… Or a bill across the line.

394
00:35:22.590 --> 00:35:27.639
Marlene Marchena: We are going to have a proportion to their weights, for example.

395
00:35:28.450 --> 00:35:34.450
Marlene Marchena: We define this function, allocate a total in cents, And we have a weight.

396
00:35:35.050 --> 00:35:36.980
Marlene Marchena: We're going to have this.

397
00:35:37.890 --> 00:35:43.589
Marlene Marchena: We are going to share these totals of cents between the weights.

398
00:35:44.510 --> 00:35:50.190
Marlene Marchena: That's a function. For example, We are going to test.

399
00:35:50.910 --> 00:35:56.610
Marlene Marchena: examples. If I… Share a thousand cents.

400
00:35:57.280 --> 00:35:59.909
Marlene Marchena: 10… $10? 10 euros?

401
00:36:00.580 --> 00:36:02.020
Marlene Marchena: between two parts.

402
00:36:02.210 --> 00:36:05.810
Marlene Marchena: It's going to be… 500 for each.

403
00:36:06.440 --> 00:36:12.390
Marlene Marchena: if I'm going to share… One south… one south in between.

404
00:36:12.680 --> 00:36:19.870
Marlene Marchena: this… 3… Between 3 and 1.

405
00:36:20.390 --> 00:36:24.520
Marlene Marchena: I'm going to share in… In this proportion.

406
00:36:25.050 --> 00:36:26.170
Marlene Marchena: It loots.

407
00:36:26.570 --> 00:36:27.660
Marlene Marchena: Correct.

408
00:36:29.460 --> 00:36:30.590
Marlene Marchena: Okay.

409
00:36:32.980 --> 00:36:37.649
Marlene Marchena: And nothing looked suspicious so far.

410
00:36:41.040 --> 00:36:41.990
Marlene Marchena: Okay.

411
00:36:42.110 --> 00:36:44.359
Marlene Marchena: And we're going to test this property.

412
00:36:45.710 --> 00:36:49.910
Marlene Marchena: All the parts must… Add up to the original.

413
00:36:51.750 --> 00:36:55.270
Marlene Marchena: I'm going to use hypothesis to test this.

414
00:36:55.590 --> 00:36:57.410
Marlene Marchena: property.

415
00:36:58.720 --> 00:37:00.810
Marlene Marchena: I use this range.

416
00:37:02.600 --> 00:37:04.790
Marlene Marchena: And test this function.

417
00:37:06.080 --> 00:37:08.639
Marlene Marchena: what I have here is this error.

418
00:37:09.420 --> 00:37:13.140
Marlene Marchena: For example, If I allocate 1 cent.

419
00:37:14.550 --> 00:37:17.940
Marlene Marchena: It is split into equal parts.

420
00:37:18.390 --> 00:37:23.440
Marlene Marchena: the answer is going to be zero. The sense disappear.

421
00:37:30.640 --> 00:37:32.449
Marlene Marchena: Let's understand the failure.

422
00:37:32.680 --> 00:37:33.630
Marlene Marchena: Okay.

423
00:37:33.970 --> 00:37:35.500
Marlene Marchena: as I, I said.

424
00:37:35.760 --> 00:37:37.449
Marlene Marchena: The scents disappear?

425
00:37:40.240 --> 00:37:46.980
Marlene Marchena: I'm here… I have another example here. If I use…

426
00:37:47.420 --> 00:37:54.109
Marlene Marchena: 1,000 cents, and split in three equal parts. I'm going to share…

427
00:37:54.700 --> 00:38:02.359
Marlene Marchena: these values, which is not exactly the original value. So, 1 cent disappear.

428
00:38:03.610 --> 00:38:05.300
Marlene Marchena: Using roaming here.

429
00:38:10.920 --> 00:38:12.030
Marlene Marchena: Okay.

430
00:38:12.140 --> 00:38:14.250
Marlene Marchena: the fits.

431
00:38:14.600 --> 00:38:18.840
Marlene Marchena: It's… it's just… I use,

432
00:38:18.970 --> 00:38:24.299
Marlene Marchena: a known method… method, the next largest remainder… reminder method.

433
00:38:24.490 --> 00:38:29.150
Marlene Marchena: That is basically… we… Don't lose…

434
00:38:29.340 --> 00:38:42.640
Marlene Marchena: Once we do the shares, the… what… the reminder is then redistributed, is added. So, at the end, we… we have the… the last sent.

435
00:38:42.780 --> 00:38:49.719
Marlene Marchena: what is missing? For example, if you think You have, d' neu.

436
00:38:50.630 --> 00:38:55.400
Marlene Marchena: Ten candy, sur… And you distribute those.

437
00:38:55.740 --> 00:38:57.339
Marlene Marchena: Between 3 kids.

438
00:38:57.640 --> 00:39:10.100
Marlene Marchena: you give 3 for each, and one is left. What do you do with the one left? You need to give that one for one of the kids. The idea is that

439
00:39:10.840 --> 00:39:13.959
Marlene Marchena: Is what is implemented in this method.

440
00:39:16.300 --> 00:39:27.670
Marlene Marchena: So, if you allocate running… using this function, this corrected function, if you share this, We have the rounded.

441
00:39:28.030 --> 00:39:29.879
Marlene Marchena: One cent is left over.

442
00:39:30.220 --> 00:39:33.539
Marlene Marchena: And it's given for the first one.

443
00:39:33.710 --> 00:39:36.949
Marlene Marchena: In this case, because we have equals weight.

444
00:39:39.260 --> 00:39:49.069
Marlene Marchena: And… if we're using this… function, this corrected function, the location is… is… is… is solved.

445
00:39:51.870 --> 00:39:53.970
Marlene Marchena: The two property paths.

446
00:39:55.500 --> 00:39:57.729
Marlene Marchena: Okay, questions?

447
00:40:01.290 --> 00:40:02.250
Marlene Marchena: Okay.

448
00:40:03.480 --> 00:40:08.260
Marlene Marchena: No… The main question is where properties come from?

449
00:40:08.540 --> 00:40:12.290
Marlene Marchena: From our two examples, We, we solved that.

450
00:40:13.010 --> 00:40:17.189
Marlene Marchena: The things must add up for the sense.

451
00:40:18.170 --> 00:40:19.800
Marlene Marchena: Never reload a need.

452
00:40:20.650 --> 00:40:22.680
Marlene Marchena: For the order.

453
00:40:23.330 --> 00:40:28.069
Marlene Marchena: Business rules, whole boxes, minimum order quantity.

454
00:40:29.400 --> 00:40:34.410
Marlene Marchena: More in, more out. Need in more, needs, never miss ordering less.

455
00:40:37.130 --> 00:40:46.589
Marlene Marchena: So, properties are… are not invented in the desk. In general, they are writing somewhere… somewhere else.

456
00:40:47.000 --> 00:40:53.499
Marlene Marchena: And… Often in comments, in the documentation, in…

457
00:40:54.770 --> 00:40:58.059
Marlene Marchena: And in business rules, for example.

458
00:41:02.340 --> 00:41:03.090
Marlene Marchena: Oh.

459
00:41:04.390 --> 00:41:07.860
Marlene Marchena: So far, we… we have seen bugs in the code.

460
00:41:08.900 --> 00:41:13.269
Marlene Marchena: In the render order, in the locate, locate.

461
00:41:13.410 --> 00:41:15.149
Marlene Marchena: the Los Scent.

462
00:41:16.400 --> 00:41:21.729
Marlene Marchena: So, in both times, the property was right, and the code was wrong.

463
00:41:21.880 --> 00:41:23.400
Marlene Marchena: And we fixed the code.

464
00:41:23.680 --> 00:41:28.059
Marlene Marchena: But… Failing a test is not always a programming error.

465
00:41:33.430 --> 00:41:34.900
Marlene Marchena: Another example.

466
00:41:36.450 --> 00:41:38.830
Marlene Marchena: Accommodation nobody imagined.

467
00:41:39.030 --> 00:41:40.599
Marlene Marchena: Imagine this case.

468
00:41:41.420 --> 00:41:44.609
Marlene Marchena: For example, you have a minimum seat steam.

469
00:41:45.430 --> 00:41:48.690
Marlene Marchena: This is a form that does… does…

470
00:41:48.860 --> 00:41:51.400
Marlene Marchena: That's what the person is going to feel.

471
00:41:51.700 --> 00:41:54.940
Marlene Marchena: It'll fill a minimum, a maximum, and order quantity.

472
00:41:55.360 --> 00:41:57.880
Marlene Marchena: This is a very simple example.

473
00:42:00.550 --> 00:42:09.660
Marlene Marchena: Individually, each value is correct. We have a minimum, it's greater than zero. A maximum is greater than the minimum.

474
00:42:09.780 --> 00:42:11.690
Marlene Marchena: A multiple is positive.

475
00:42:11.810 --> 00:42:13.860
Marlene Marchena: But…

476
00:42:14.140 --> 00:42:21.140
Marlene Marchena: no multiple of 5 is in between 16 and 19.

477
00:42:22.220 --> 00:42:26.870
Marlene Marchena: So… The question is, where is the… where is the problem?

478
00:42:33.080 --> 00:42:37.420
Marlene Marchena: a property. We can… actually, we need to…

479
00:42:38.020 --> 00:42:44.350
Marlene Marchena: To check that every configuration from the form, I set at least one quantity to order.

480
00:42:44.980 --> 00:42:50.049
Marlene Marchena: Hey, actually, we… we forgot to check

481
00:42:50.290 --> 00:43:01.070
Marlene Marchena: something. If the combination of these… all these three values actually Allows us to have a…

482
00:43:02.070 --> 00:43:04.260
Marlene Marchena: A valid order.

483
00:43:06.380 --> 00:43:13.519
Marlene Marchena: Okay, this… When I find an asset configuration.

484
00:43:14.660 --> 00:43:20.850
Marlene Marchena: is… is… With this, has a feasible… a feasible quantity.

485
00:43:22.800 --> 00:43:29.480
Marlene Marchena: We run a test, for example, test that every accepted configuration is feasible.

486
00:43:30.250 --> 00:43:31.639
Marlene Marchena: And we run.

487
00:43:31.910 --> 00:43:33.869
Marlene Marchena: At least this, for example.

488
00:43:35.690 --> 00:43:39.700
Marlene Marchena: hypothesis… Can find something like this.

489
00:43:39.960 --> 00:43:46.309
Marlene Marchena: And say, okay, for example, It… it gives me something to relate…

490
00:43:46.570 --> 00:43:54.900
Marlene Marchena: Like this, as a simple example, just… To say that it's… this.

491
00:43:55.600 --> 00:43:58.129
Marlene Marchena: It's the same failure that we presented.

492
00:44:02.290 --> 00:44:08.369
Marlene Marchena: Okay, that… The ordering code is right, the form is the…

493
00:44:08.930 --> 00:44:17.230
Marlene Marchena: is just missing some checking. We need to create something, a function, that checks that the combination of these

494
00:44:17.510 --> 00:44:23.859
Marlene Marchena: Three values actually allow, valid order.

495
00:44:28.260 --> 00:44:30.910
Marlene Marchena: Another… Case.

496
00:44:32.500 --> 00:44:38.730
Marlene Marchena: That is correct, but it's still wrong. For example, a shop sells fresh products.

497
00:44:39.270 --> 00:44:47.050
Marlene Marchena: We expect, I expect the sales before the product expire is about… 40 units.

498
00:44:47.700 --> 00:44:52.559
Marlene Marchena: But the supplier accepts orders of at least 60 units.

499
00:44:53.370 --> 00:44:56.510
Marlene Marchena: A code applies the rule correctly.

500
00:44:56.670 --> 00:45:02.819
Marlene Marchena: If I need 40, and the minimum is 60, the order should be 60.

501
00:45:03.360 --> 00:45:10.099
Marlene Marchena: But… We… we know that 20 units are expected to expire unsold.

502
00:45:12.730 --> 00:45:16.040
Marlene Marchena: But the rule already made a choice.

503
00:45:16.200 --> 00:45:19.659
Marlene Marchena: Always order, even if it means waste.

504
00:45:20.360 --> 00:45:24.849
Marlene Marchena: But other option, order nothing, and risk running out.

505
00:45:25.120 --> 00:45:26.819
Marlene Marchena: was never considered.

506
00:45:27.190 --> 00:45:34.120
Marlene Marchena: We'll never consider it. So… The desk can make the choice, but only the business

507
00:45:37.620 --> 00:45:44.030
Marlene Marchena: Only the business can know, so maybe it's not correct. Only the business know exactly what

508
00:45:44.340 --> 00:45:46.630
Marlene Marchena: If it's good or bad for them.

509
00:45:50.600 --> 00:46:00.380
Marlene Marchena: I… I'm going to resume what, from my point of view, is… is… is interesting to check, is, for example.

510
00:46:00.570 --> 00:46:01.580
Marlene Marchena: the code.

511
00:46:02.280 --> 00:46:06.710
Marlene Marchena: I present here three levels of Correctness.

512
00:46:07.650 --> 00:46:13.609
Marlene Marchena: Level 1 deco, The question is, does this code apply the rules?

513
00:46:14.710 --> 00:46:18.020
Marlene Marchena: Which has solved these two functions.

514
00:46:19.490 --> 00:46:21.419
Marlene Marchena: The second level, the rule.

515
00:46:23.940 --> 00:46:29.409
Marlene Marchena: Is this… do the rules fit together? For example, this combination?

516
00:46:30.120 --> 00:46:31.829
Marlene Marchena: And the real world.

517
00:46:32.270 --> 00:46:35.459
Marlene Marchena: Do the rules give what the business needs?

518
00:46:35.990 --> 00:46:41.089
Marlene Marchena: It's this combination what the business is… is… wants?

519
00:46:42.940 --> 00:46:45.559
Marlene Marchena: So, properties can check the first two.

520
00:46:45.910 --> 00:46:57.300
Marlene Marchena: The third one, they can raise questions, but the answer is… is something that the…

521
00:46:59.080 --> 00:47:08.450
Marlene Marchena: can… can give an answer. This… the business, the specialist needs to… Check this part.

522
00:47:10.010 --> 00:47:11.670
Marlene Marchena: Okay, who is wrong?

523
00:47:13.850 --> 00:47:20.820
Marlene Marchena: when you hypothes find a contrad sample, something is… is happening. So, what we could check?

524
00:47:21.480 --> 00:47:22.510
Marlene Marchena: Rakut?

525
00:47:23.780 --> 00:47:27.450
Marlene Marchena: If… if we have a valid input, right rules.

526
00:47:27.570 --> 00:47:30.880
Marlene Marchena: the code of race. We just fix the God.

527
00:47:31.450 --> 00:47:32.510
Marlene Marchena: Rules.

528
00:47:33.410 --> 00:47:38.229
Marlene Marchena: that God follows the rules, the rules contradict each other.

529
00:47:38.960 --> 00:47:41.099
Marlene Marchena: We need to check the specification.

530
00:47:43.810 --> 00:47:45.100
Marlene Marchena: a property.

531
00:47:46.350 --> 00:47:52.790
Marlene Marchena: That rule was too strong. Provide the property. We need to just…

532
00:47:53.150 --> 00:48:02.800
Marlene Marchena: Maybe the property, what we're expecting is… is not what is… Is… is not correct.

533
00:48:03.900 --> 00:48:05.340
Marlene Marchena: And a generator.

534
00:48:06.250 --> 00:48:08.779
Marlene Marchena: The inputs that we're going to put

535
00:48:10.280 --> 00:48:13.919
Marlene Marchena: The strategy, what the… what the values are…

536
00:48:14.080 --> 00:48:16.719
Marlene Marchena: Are going to pass in the strategy.

537
00:48:17.560 --> 00:48:20.859
Marlene Marchena: So maybe there, I… they need the…

538
00:48:21.040 --> 00:48:24.780
Marlene Marchena: The knowledge of… of… if they are valid.

539
00:48:24.910 --> 00:48:25.960
Marlene Marchena: inputs.

540
00:48:27.270 --> 00:48:31.700
Marlene Marchena: And we give this to… The failures in itself.

541
00:48:36.290 --> 00:48:37.480
Marlene Marchena: Limits.

542
00:48:39.370 --> 00:48:45.410
Marlene Marchena: Hypothesis test, Test a finite set of generated inputs.

543
00:48:45.650 --> 00:48:52.989
Marlene Marchena: And… It doesn't mean that it's not going to prove this is correct.

544
00:48:53.680 --> 00:48:59.090
Marlene Marchena: If no contract sample is found, it's… It's just evidence, not proof.

545
00:49:01.470 --> 00:49:02.639
Marlene Marchena: I don't know.

546
00:49:03.160 --> 00:49:12.300
Marlene Marchena: writing the generator, as you have mentioned, is… is not… is the hard part. What values we need to…

547
00:49:14.510 --> 00:49:18.689
Marlene Marchena: To test what values is going… are… are required.

548
00:49:19.030 --> 00:49:26.150
Marlene Marchena: Are, are valid to test what my, my function, my… my property.

549
00:49:29.450 --> 00:49:36.190
Marlene Marchena: And as you say, you could… I think that part, sometimes you need domain knowledge.

550
00:49:38.820 --> 00:49:41.529
Marlene Marchena: And properly check the code against the rules.

551
00:49:44.270 --> 00:49:50.420
Marlene Marchena: And, for example, But not that the rules are exactly what the business needs.

552
00:49:53.530 --> 00:49:54.260
Marlene Marchena: Is this.

553
00:49:54.260 --> 00:49:56.489
Gabor Szabo: Yes, there is a question now I just noticed.

554
00:49:56.490 --> 00:49:56.850
Marlene Marchena: Yes.

555
00:49:56.850 --> 00:50:05.890
Gabor Szabo: a couple of statements ago, minutes ago, maybe? How does hypothesis raise the question in the example of 20 wasted units?

556
00:50:08.430 --> 00:50:09.640
Marlene Marchena: Okay…

557
00:50:14.040 --> 00:50:15.010
maria: Yes, so you mentioned.

558
00:50:15.010 --> 00:50:19.940
Marlene Marchena: No, actually… It's… it's not that it's going…

559
00:50:20.690 --> 00:50:23.039
Marlene Marchena: It's not going to raise a…

560
00:50:23.370 --> 00:50:28.990
Marlene Marchena: It's not going to describe that kind of… of… of… Oof.

561
00:50:30.490 --> 00:50:31.630
Marlene Marchena: Problems.

562
00:50:31.940 --> 00:50:35.429
Marlene Marchena: This is a real situation.

563
00:50:35.620 --> 00:50:41.720
Marlene Marchena: were the… Where the… Test.

564
00:50:41.990 --> 00:50:44.319
Marlene Marchena: Do what is… needs to be…

565
00:50:44.800 --> 00:50:49.510
Marlene Marchena: Don't, but actually, it doesn't mean that the business

566
00:50:50.810 --> 00:50:58.030
Marlene Marchena: It's convenient for the business. It's not easy. Any comments?

567
00:50:58.840 --> 00:51:03.310
maria: Yeah, so it's, like, more showing limitation of the library.

568
00:51:05.360 --> 00:51:06.840
Marlene Marchena: Now, the,

569
00:51:14.200 --> 00:51:15.820
Marlene Marchena: I didn't go worse.

570
00:51:15.820 --> 00:51:17.990
maria: It's a… yeah, it's the next one.

571
00:51:17.990 --> 00:51:18.790
Marlene Marchena: And it's…

572
00:51:18.790 --> 00:51:21.530
maria: Yeah, the real-world example from…

573
00:51:22.520 --> 00:51:24.350
Marlene Marchena: Sorry, I don't know.

574
00:51:24.350 --> 00:51:28.919
maria: Yeah, from Limits, yeah, from here. The slide that is called Limits.

575
00:51:28.920 --> 00:51:32.140
Marlene Marchena: Where are the limits? Do I don't… Limits.

576
00:51:32.610 --> 00:51:33.300
maria: Yeah.

577
00:51:35.990 --> 00:51:40.030
Marlene Marchena: But it's, it's a, it's a real… it's a real war.

578
00:51:45.890 --> 00:51:55.330
maria: Yeah, so, okay, so you're stating that, basically, you… like, that is a problem that this tool cannot help us, that you still need some human judgment.

579
00:51:57.340 --> 00:51:58.239
maria: In this case.

580
00:51:58.240 --> 00:52:01.100
Marlene Marchena: Yes, yes, actually, yes, yes.

581
00:52:01.730 --> 00:52:02.830
maria: Okay, thank you.

582
00:52:04.390 --> 00:52:09.329
Marlene Marchena: No, it's not that the library is going to give you the solution, no.

583
00:52:10.980 --> 00:52:13.700
Marlene Marchena: The library is going to test,

584
00:52:13.700 --> 00:52:14.980
Moshe Stein: It's not AI.

585
00:52:15.770 --> 00:52:16.999
Marlene Marchena: It's another one?

586
00:52:19.650 --> 00:52:21.260
maria: Not AI, yeah.

587
00:52:21.260 --> 00:52:23.590
Marlene Marchena: AI, no, no.

588
00:52:26.970 --> 00:52:28.410
Marlene Marchena: At the, hip.

589
00:52:29.100 --> 00:52:36.850
Marlene Marchena: Okay, I'm going to… just to conclude… We can't automate the inputs.

590
00:52:37.070 --> 00:52:41.749
Marlene Marchena: We can automate the search for the contrary samples.

591
00:52:42.690 --> 00:52:49.420
Marlene Marchena: we are starting to automate the proposed… proposal of the properties, maybe AI.

592
00:52:50.040 --> 00:52:55.209
Marlene Marchena: But how do we know that the properties we test describe the problem we want to solve?

593
00:52:55.770 --> 00:52:57.880
Marlene Marchena: I think that's his question.

594
00:53:00.390 --> 00:53:05.380
Marlene Marchena: And this question is not automated, it's the problem, it's the work.

595
00:53:08.850 --> 00:53:22.770
Marlene Marchena: So the… properties are… are… I think it's… it's the hard… part of… of this… This proposed. Proposed.

596
00:53:26.090 --> 00:53:28.930
Marlene Marchena: I put a D.

597
00:53:29.310 --> 00:53:38.630
Marlene Marchena: And… so… References the papers.

598
00:53:38.920 --> 00:53:40.510
Marlene Marchena: And the documentation.

599
00:53:41.010 --> 00:53:45.479
Marlene Marchena: And I think that is all my talk. Thank you. Any questions?

600
00:53:48.420 --> 00:53:57.590
Gabor Szabo: Thank you very much. If there are any questions, then please ask them now, before we stop the video recording.

601
00:53:58.340 --> 00:53:59.290
Gabor Szabo: Hmm…

602
00:53:59.660 --> 00:54:16.479
maria: Sure, so if this was, like, a real-world example with the expiring units, what was the real-world solution? Did you end up adding another parameter to express, like, how many units you can allow?

603
00:54:16.550 --> 00:54:20.370
maria: To be wasted, or something about time, yep.

604
00:54:20.370 --> 00:54:31.629
Marlene Marchena: Actually, I work with the perishable items, And inspired… inspire… The date is…

605
00:54:31.740 --> 00:54:44.560
Marlene Marchena: is considering my functions and my models. Okay. So, I put just this example as illustration, but…

606
00:54:44.890 --> 00:54:51.689
Marlene Marchena: Actually, there are… For perishables, they consider its expire date.

607
00:54:51.860 --> 00:54:54.340
Marlene Marchena: In the functions, in the model.

608
00:54:54.340 --> 00:54:55.950
maria: Okay.

609
00:54:55.950 --> 00:55:00.439
Marlene Marchena: This is a very, very simple example, just to show you that

610
00:55:00.700 --> 00:55:10.440
Marlene Marchena: The real world is more complicated than just, I think… It's…

611
00:55:10.660 --> 00:55:19.950
Marlene Marchena: The idea is you try to model the reality, and reality is very complex, so how… the question is how to…

612
00:55:20.570 --> 00:55:23.650
Marlene Marchena: You translate that reality into code?

613
00:55:24.270 --> 00:55:28.060
Marlene Marchena: And once we… Are able to do that.

614
00:55:29.690 --> 00:55:37.499
Marlene Marchena: You define these properties, For example, for its pirate date and its sample.

615
00:55:37.750 --> 00:55:46.050
Marlene Marchena: you… Order products that Have a valid spare date, and when you

616
00:55:47.560 --> 00:55:55.550
Marlene Marchena: A new supplier guarantee when the… For you, inspire…

617
00:55:55.830 --> 00:55:59.140
Marlene Marchena: A days of… shelf life.

618
00:55:59.690 --> 00:56:01.010
Marlene Marchena: Things like that.

619
00:56:01.450 --> 00:56:07.229
Marlene Marchena: You need to translate into your functions, into code and properties.

620
00:56:08.050 --> 00:56:12.189
Marlene Marchena: And once you do that, Only that?

621
00:56:12.440 --> 00:56:13.789
Marlene Marchena: You can run.

622
00:56:14.370 --> 00:56:16.419
Marlene Marchena: Hypothesis or your testing?

623
00:56:16.750 --> 00:56:21.870
Marlene Marchena: As mentioned, maybe PyTest, you can use PyTest, different kind of tests.

624
00:56:22.460 --> 00:56:29.630
Marlene Marchena: But only if… Previously, you defined very well what your… You want to test.

625
00:56:34.730 --> 00:56:50.280
maria: And do I understand correctly that when you add example, it means that during any test run, it's guaranteed to run that combination of parameters? But otherwise, it may choose different,

626
00:56:50.990 --> 00:56:57.729
maria: Kind of… it may select, combination of parameters randomly every time.

627
00:56:58.830 --> 00:56:59.610
Marlene Marchena: -Oh.

628
00:57:00.070 --> 00:57:10.520
Marlene Marchena: No, you… You define your… Generator? Generator… Right.

629
00:57:10.520 --> 00:57:27.480
maria: But within that generator, like, you have a generator for, say, 3 parameters, so the combination between these generators is immense. So, from what Gabor was saying earlier, it sounds like it runs… it selects some combinations.

630
00:57:27.790 --> 00:57:40.230
maria: Right? It doesn't run through every possible combination of the three. So, my understanding… is my understanding of example correct? That when you put example, you guarantee that it always runs

631
00:57:40.350 --> 00:57:40.930
maria: Exactly.

632
00:57:40.930 --> 00:57:41.660
Marlene Marchena: I'm just kidding.

633
00:57:41.860 --> 00:57:42.350
maria: Okay.

634
00:57:42.350 --> 00:57:57.000
Marlene Marchena: Yeah, and… and there is also… you have in the, in the files a .hypothesis, file, where, Hypothesis is going to save all these, failures.

635
00:57:57.110 --> 00:58:07.409
Marlene Marchena: But it's always a good practice, if you want, to put the example example here.

636
00:58:07.880 --> 00:58:11.960
Marlene Marchena: Because you guarantee that you are running this one.

637
00:58:12.510 --> 00:58:19.190
Marlene Marchena: for example, in the EU, Rely only in thought hypothesis.

638
00:58:19.810 --> 00:58:22.810
Marlene Marchena: maybe it's… it's local. You can…

639
00:58:23.170 --> 00:58:33.290
Marlene Marchena: It could have happened that if you move to your production, it doesn't move with it.

640
00:58:33.640 --> 00:58:43.260
Marlene Marchena: So, it's… Maybe to be… Really certainly that it's going to use the one you are interested, maybe, directly.

641
00:58:46.170 --> 00:58:46.819
maria: Thank you.

642
00:58:53.370 --> 00:58:57.320
dn: Now, somebody used the dreaded word AI earlier.

643
00:58:58.980 --> 00:59:07.480
dn: Why would you use Hypothesis? Why would you not ask one of the models to write your tests for you?

644
00:59:12.330 --> 00:59:13.770
Marlene Marchena: There are many…

645
00:59:15.370 --> 00:59:27.879
Marlene Marchena: I think… okay, for example, you use AI, and the AI writes the test for you. You can have several tests wrote, but the same AI, but…

646
00:59:28.380 --> 00:59:35.560
Marlene Marchena: as I say at the beginning, if you created the… the functions.

647
00:59:35.800 --> 00:59:43.560
Marlene Marchena: and that this… you and the same AI, or the same person, you… you have the same…

648
00:59:43.700 --> 00:59:46.000
Marlene Marchena: blind spots.

649
00:59:48.010 --> 00:59:54.569
Marlene Marchena: I… I wanted to use hypotheses just to have a…

650
00:59:55.450 --> 01:00:01.140
Marlene Marchena: Another check, more carefully check, a different kind of Test.

651
01:00:01.560 --> 01:00:17.630
Marlene Marchena: Just to be sure that a different… a different way Yes, to… Be sure that… Let's see.

652
01:00:21.140 --> 01:00:25.170
Marlene Marchena: A second… hmm… He has to be…

653
01:00:25.490 --> 01:00:26.520
Gabor Szabo: It's like a convenience?

654
01:00:26.520 --> 01:00:30.080
Marlene Marchena: These… those tests are… are…

655
01:00:31.180 --> 01:00:47.829
Marlene Marchena: have a different approach, especially… maybe you are not going to use hypotheses for all your tests, because you don't need to run for all, but maybe for those functions, those classes that are important.

656
01:00:48.030 --> 01:00:54.329
Marlene Marchena: And you need to have a second check, from a point of view.

657
01:00:58.380 --> 01:01:00.920
Marlene Marchena: I don't know if I answered your question.

658
01:01:04.010 --> 01:01:10.429
dn: Yes, I agree with what you're saying. Definitely a good idea. That's…

659
01:01:10.600 --> 01:01:18.989
dn: The idea that having a different approach so that you don't have the same blind spots is a necessity, which is why some development

660
01:01:19.260 --> 01:01:22.650
dn: Departments will have a separate testing department.

661
01:01:22.960 --> 01:01:27.080
dn: You end up with that second person's point of view.

662
01:01:27.210 --> 01:01:32.899
dn: Not… hopefully not repeating the same errors or,

663
01:01:33.300 --> 01:01:40.730
dn: interpretations of something which might be slightly ambiguous in a specification.

664
01:01:41.300 --> 01:01:48.640
dn: And yes, I agree with the comment in the text chat that at least we can explain our tests.

665
01:01:49.480 --> 01:01:53.260
dn: Whereas with the AI, we either accept that it's…

666
01:01:53.770 --> 01:02:01.050
dn: Done a well-rounded set of tests, or… or… or we… or we… Well, we don't.

667
01:02:01.390 --> 01:02:05.350
dn: Blind faith. Blind faith, not a good idea in testing.

668
01:02:05.590 --> 01:02:15.990
Marlene Marchena: I mean, sometimes people don't even check the testers, so maybe a second approach is… That's important.

669
01:02:21.010 --> 01:02:21.840
Gabor Szabo: Who?

670
01:02:22.290 --> 01:02:25.189
Gabor Szabo: Yeah, so thank you, I think,

671
01:02:25.540 --> 01:02:32.349
Gabor Szabo: I mean, I'm sure that I'm… thank you. I think there are no more questions that I see, so…

672
01:02:32.530 --> 01:02:41.380
Gabor Szabo: I think we can finish the video recording, and then, as I mentioned, people can stay on, and we can continue the conversation.

673
01:02:41.510 --> 01:02:47.019
Gabor Szabo: Without the scare of the recording, and,

674
01:02:47.700 --> 01:02:59.539
Gabor Szabo: So, I wanted to thank you again, Marlene, for giving this presentation, and I would like to thank everyone who was present and asked questions or made comments.

675
01:02:59.840 --> 01:03:19.729
Gabor Szabo: And I would like to thank also all the people who are on YouTube and watching this video, and liking the video, and following the channel, and check the future events below the video, and the notes and links also below the video, and hope to see you at one of our future events. So, thank you very much.

676
01:03:19.730 --> 01:03:20.879
Marlene Marchena: Thank you. Thank you.

