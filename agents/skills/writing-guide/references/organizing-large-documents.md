# 组织长文档

## 决定用一篇长文还是拆成多篇

先看读者会怎样进入文档，以及他们是否需要连续完成一组任务。面向初学者的入门概览、操作指南和概念介绍通常适合较短的页面。读者可以只学眼前需要的概念，再按链接进入下一页。深度教程、最佳实践和命令行参考可以更长，尤其适合已经掌握基本工具和术语的读者。教程有贯穿多个步骤的目标时，可以保留一条连续的路径。各部分能够独立完成时，可以拆成几篇，并在必要处说明前置步骤和下一站。

按读者查找资料的方式安排入口。习惯站内搜索的读者需要能从搜索结果直接进入解决某个问题的页面。习惯在浏览器里查找的读者，可能更适合同页的目录和全文搜索。长篇命令行参考通常用来查一个命令或选项，因此每个条目应有可定位的标题，并写足局部阅读所需的上下文。

> Hong finds reading long documents difficult and disorientating. He prefers to use site search to find answers to his questions.
>
> Rose is comfortable navigating large documents. She often uses the built-in page search feature in her web browser to find useful information on the current page.

这两种读法对拆页的要求不同。若两类读者都常见，可以为长文的主要小节提供可独立链接的入口，让站内搜索和页内搜索都能定位到答案附近。

## 写大纲并按使用顺序组织

先列出高层大纲，让每个条目说明一个概念或完成一项任务。写步骤前，如果读者会疑惑为什么要做，就先说明这一步会为后文提供什么结果。先解释概念，再让读者在示例项目或自己的工作中应用。把背景放到读者会用到它的地方。项目历史对入门操作帮助有限时，可以放到正文后面的延伸阅读。多人参与撰写、审阅或验证时，起草前先共享大纲，确认内容及先后顺序。

以网页无障碍审计教程为例，先交代读者会用审计报告修复什么问题，再让他们运行工具。

> Introduce a browser plugin that audits the accessibility of web pages; explain that the reader will use the results of the audit report to fix several bugs.
>
> List the steps to run the plugin and audit the accessibility of a web page.

下面的教程大纲改写把读者进入教程前要确认的事项放在一起。

Prev:

```markdown
## The history of the project

Describes the history of the development of the project.

## Prerequisites

Lists concepts the reader should be familiar with prior to starting, as well as
any software or hardware requirements.

## The design of the system

Describes how the system works.

## Audience

Describes who the tutorial is aimed at.

## Setting up the tutorial

Explains how to configure your environment to follow the tutorial.

## Troubleshooting

Explains how to diagnose and solve potential problems that might occur when
working through the tutorial.

## Useful terminology

Lists definitions of terms that the reader needs to know to follow the
tutorial.
```

After:

```markdown
## Audience

Describes who the tutorial is aimed at.

## Prerequisites

Lists concepts the reader should be familiar with prior to starting, as well as
any software or hardware requirements.

## Setting up the tutorial

Explains how to configure your environment to follow the tutorial.

## Useful terminology

Lists definitions of terms that the reader needs to know to follow the
tutorial.
```

改后先让读者确认教程适合自己，再确认知识和设备要求，最后了解如何配置环境及需要理解哪些术语。项目历史和完整系统设计可以在需要时另讲。排错信息放在相关操作附近或独立的排错章节，读者遇到问题时可以直接查。

## 用导言约定范围和前置知识

导言应让读者判断主题是否相关、自己能否开始，以及哪些相关任务由其他文档负责。说明正文能帮助读者完成什么，并列出会影响能否跟上的知识或环境。只需写出会改变读者选择的范围边界。完成初稿后，把正文与导言、大纲对照，核实承诺的内容确实出现，前置条件也与实际步骤一致。

```markdown
This document explains how to publish Markdown files using the Froobus system.
Froobus is a publishing system that runs on a Linux server and converts
Markdown files into HTML pages. This document is intended for people who are
familiar with Markdown syntax. To learn about the syntax, see the Markdown
reference. You also need to be comfortable running simple commands in a
Linux terminal. This document doesn't include information about installing or
configuring a Froobus publishing system. For information on installing Froobus,
see Getting started.
```

这个导言先说明文档教读者发布 Markdown，再分别交代 Markdown 和 Linux 终端的前置知识。安装和配置需要另查时，它给出具体入口，读者可以先完成设置再回来继续。

Prev:

```markdown
This guide lists best practices for working with the F@ programming language.
F@ was developed in 2011 as an open source community project. This guide
supplements the F@ style guide. In addition to the best practices in this guide,
make sure you also install the F@ command-line linter and run it on your code.
The programming language is widely adopted in the health industry. If you have
suggestions for additions to the list of best practices, file an issue in the
F@ documentation repository.
```

After:

```markdown
This guide lists best practices for working with the F@ programming language.
Before you review this guide, complete the introductory tutorial for new F@
developers. This guide supplements the F@ style guide. In addition to the best
practices in this guide, make sure you also install the F@ command-line linter
and run it on your code. If you have suggestions for additions to the list of
best practices, file an issue in the F@ documentation repository.
```

改后的 F@ 导言补上了实际的入门前置任务，让读者先知道自己是否能直接阅读最佳实践。语言的开发年份和行业使用情况移出导言。风格指南、命令行检查工具和反馈入口仍有直接用途，因此保留。

## 用标题、目录和链接帮助定位

目录随正文层级排列，并在界面允许时显示读者所在位置。标题和小标题写出读者要完成的任务或查阅的对象。需要时用简短导语说明本节的目标，用小结帮助读者检查结果，用链接引向相关参考或下一项任务。读者已有足够的背景、通常直接按命令名查找时，标题可以用约定的术语或工具名称。

创建网站的读者通常先找 `Creating the site`。他们不一定知道创建过程要经过 `Initializing the Froobus framework`，也未必会搜索 `Running the carambola command`。可以让上级标题写读者的目标，下级标题写为此需要执行的命令。

带有多个子节的上级标题后，补一句能解释这些子节为什么在一起的话。已有短标题能在当前上下文独立交代内容时，正文可以直接推进到有用信息。

Prev:

```markdown
## Creating the site
### Running the carambola command
```

After:

```markdown
## Creating the site

To create the site, you run the `carambola` command-line tool. The command
displays a series of prompts to help you configure the site.

### Running the carambola command
```

新增的两句说明 `carambola` 为什么出现在创建网站这一节，以及运行时会看到什么。读者进入具体命令前，就能把工具和自己的任务对应起来。

下面的目录调整把扁平的标题改成按任务排列的层级。

Prev:

```markdown
About this tutorial
Advanced topics
Build the asset navigation tree
Define resource paths
Defining and building projects
Launch the development environment
Defining and building resources
What's next
Define image resources
Audience
See also
Build an image resource
Define an image project
Build an image project
Setting up the tutorial
Select the tutorial asset root
About this guide
```

After:

```markdown
## About this tutorial

### Audience

### About this guide

### Advanced topics

## Setting up the tutorial

### Select the tutorial asset root

### Launch the development environment

### Build the asset navigation tree

### Define resource paths

## Defining and building resources

### Define image resources

### Build an image resource

## Defining and building projects

### Define an image project

### Build an image project

## Defining and building databases

### Define a database

### Build a database

## Pushing, publishing, and viewing a database

### Push a database

### Publish a database

### View a database

## Configuring display rules for point data

### Define, configure, and build vector data

## See also

### Sample data files

## What's next
```

改后，读者先找到受众和环境设置，再按资源、项目及数据库的层级往下做。定义、构建和发布各有位置，参考资料和后续任务在末尾。改后示例也补了原目录里没有列出的任务。整理真实文档时，只有正文确实覆盖了这些任务，目录才应列入它们。

## 在读者需要时补充信息

把新术语和概念放到首次依赖它们的步骤附近。段落很长时，根据材料关系使用标题、列表、表格或图示。步骤很多时，按可完成的子任务分成几个短步骤组。每组让读者知道已经完成了什么，再引入下一层条件或复杂操作。

先用能走通的简单示例，再增加功能和变化。

> For example, in a tutorial for creating forms, start by explaining how to handle text responses, and then introduce other techniques to handle multiple choice, images, and other response types.

读者先完成文本回答的处理，就有了一条能走通的表单流程。再加入多项选择、图片和其他回答类型时，可以把各项新增处理与已完成的流程对照。
