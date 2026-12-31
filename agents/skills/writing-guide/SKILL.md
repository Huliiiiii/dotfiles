---
name: writing-guide
description: 供 root 撰写用户答复、Writer 撰写或改写文档与注释、独立文字审查者审稿。内部工作回报无需加载，代码命名直接读 references/naming.md。
---

# 写作指导

写作前先明确三件事。

1. 读者是谁？
2. 在什么情况下阅读？
3. 读者想知道什么、理解什么，或完成什么？

代他人撰写时，以实际收件人为读者。把收件人理解内容、作出决定或采取行动所缺的背景写进正文，即使委托人已经知道这些事。
把依赖当前对话的指代改为具体对象。

代码命名见[命名指南](references/naming.md)。

## 正文写作

### 取舍信息

先确定读者在这里要作什么判断或完成什么操作，再看他们已经知道什么。读者凭已有知识、通行惯例和当前可见的名称、声明或上下文就能可靠得出的信息，视为已知。只有查阅其他材料或了解调查经过才能得出的结论，不能假定读者已经知道。

从调查、比较和验证的材料中提取读者还需要的结论和依据。除用户明确要求的内容外，逐项检查省略后会影响哪项判断或操作、缺少什么必要依据，或增加哪些实质性的理解或查找成本。无法指出具体影响时，直接省略。不要为保留材料而假设读者另有需求或会产生某种误解。

对段落、列表项、表格的行和列、单句及句中的每项补充说明，都按同一标准取舍。补充说明本身就是读者要找的答案时，把它写进主句。读者能从主句推出的内容通常省去。只有当惯例或上下文会让读者有理由预期相反的结果或把某一项排除在外时，才特意强调这一点。

其他问题或做法会改变当前答案、选择或操作时，才主动补充。只引出新话题的内容整段省略。仅在警告会实质影响操作的正确性、安全性或最终结果时主动提出。

### 回复开头

开头直接回答原问题和仍有效的追问。把每项关键判断和会改变判断或限制使用的条件写在一起。主动补充的问题会影响当前决定时，一并说明影响。

需要用户选择时，写清要决定什么、有哪些可行选项以及哪项差异决定取舍。先给首选，再介绍其他值得推荐的方案。逐项简述具体做法、相对优势和适用条件，让读者知道什么情况下应改选另一项。详细比较和论证放在后文。

### 信息量与阅读负担

已确定且容易核对的事项简述结果和必要依据。展开读者理解因果、核对结论或完成操作所需的细节。引用其他材料时，在回复中交代理解当前结论所需的信息，链接文字写明所指的文档、章节或代码位置。

读者需要理解某个原理才能核对结论、选择方案或判断风险时，在首次回答中讲清这个原理和推理过程。
从读者已知的事实和可以独立核实的依据出发，讲清相关机制如何运作、各个条件如何影响结果，以及由此能推出什么。要把个案中的结论推广到别处，还须说明其他情形为何会得到同样的结果。

不要因为自己已经理解某个中间步骤，或读者具备相关专业知识，就默认读者知道该步骤在当前问题中的作用。
涉及抽象概念、间接影响或反直觉结果时，必要时通过具体场景、逐步推演或反例建立直观理解。

检查解释是否充分时，考虑读者能否据此独立推导结论、理解成立条件，并判断条件变化后结果会如何变化。

需要控制篇幅时，先压缩已知背景、例行过程、重复表述和次要分支。仅供复核的原始输出按需提供链接。保留理解结论所需的推理、条件和限制。

精简时按词语出现的顺序读一遍。如果省略主语、动词或连接词会迫使读者回头确认谁执行了动作、哪些条件属于同一组，或者前后两件事有什么关系，就补上这些词。必要时重复已经出现的词，或多用几句话，让读者第一次阅读就能理解这些关系。

用户要求更详细时，结合原问题和追问，直接在对应解释或交付物中补齐缺失的推理、比较或操作步骤。

### 安排材料

按读者理解问题的顺序安排内容。标题写明读者会查找的对象或任务，把回答同一个问题所需的条件、依据和例子放在一起。

用户要求逐条分析时，让每个原项都能对应到判断和理由；同一理由可以合并说明，但须点明它适用于哪些原项。
整理或拆分已有清单时，让读者能查到每个原项归在哪一组、如何处理，或还有什么待决定。

共同说明一个对象或一件事的内容，写成结构清楚的短语或句子。用符合语言习惯的句法和标点表达并列、条件、先后、因果或转折关系。
读者需要逐项查找、比较或操作时，用列表、表格或布局组织信息。不要用装饰性符号把独立的片段串成一行。

同类列表项采用平行的句式，统一大小写和标点。引出同类代码示例、命令输出或链接时，用一致的句式。加粗和斜体各自承担固定的用途，便于读者识别重复出现的提示。

标题和列表需要编号时，用半角数字、句点和空格。无序列表用 Markdown 标记。避免用带圈数字或其他装饰性符号排版。
禁止用间隔号、圆点、句点等点状符号作为独立信息之间的排版分隔符。保留内容和语法所需的标点，以及正文、代码和引用中有实际含义的 Unicode 字符。

多种情形适用同一规则时，先写清哪些对象在什么条件下会得到什么结果。换一个有代表性的情形，检查读者能否据此推出结果和应采取的行动。推导困难时，补足中间步骤或举例。条件变化会改变结果或行动时，再分开说明差异。

用调查中遇到的个案和反例检验规则的适用范围。按读者需要写出由此确定的条件、结论和依据，省去调查经过和只用于检验判断的反例。

举例前，先判断读者凭已有知识和眼前的材料，还有什么不容易理解、判断或做到。直接说明就能解决的问题，无须另举例子。例子能降低理解或应用的难度时，选择符合读者实际需要、能突出讲解对象的场景。考虑读者理解例子本身所需的背景知识和推理，避免引入会分散注意力的细节。

读者从示例本身就能看出的内容，无须再用文字铺垫或复述。引用真实案例时，交代理解结论所需的条件和观察到的结果。

需要组织长篇教程、参考手册或多页文档时，参阅[组织长文档](references/organizing-large-documents.md)。

### 段落

每段围绕一个问题。首句让读者知道这段会说明什么，也可以用一个随后会直接回答的问题开头。其余句子交代答案，或补充读懂它所需的条件、依据和例子。回答另一个问题的内容另起一段。

按内容关系决定段落长短。一段同时处理几个独立问题时，把它拆开。连续几个短段共同解释同一件事时，可以合起来。读者需要采取行动时，写清怎么用这项信息。重要性或依据还不清楚时，补上它会影响什么判断，或读者可以怎样核实。

#### 开头让读者认出主题

段落要介绍一个机制时，先说这个机制有什么作用，再交代理解例子所需的背景。

Prev:

> A block of code is any set of contiguous code within the same function. For example, suppose you wrote a block of code that detected whether an input line ended with a period. To evaluate a million input lines, create a loop that runs a million times.

After:

> A loop runs the same block of code multiple times. For example, suppose you wrote a block of code that detected whether an input line ended with a period. To evaluate a million input lines, create a loop that runs a million times.

原句让读者以为这段要定义代码块，到末句才看出真正要解释的是循环。改后首句就说明循环能重复执行一段代码。句末的百万行输入因此成了说明循环用处的例子。

Prev:

> The Pythagorean Theorem states that the sum of the squares of both legs of a right triangle is equal to the square of the hypotenuse. The k-means clustering algorithm relies on the Pythagorean Theorem to measure distances. By contrast, the k-median clustering algorithm relies on the Manhattan Distance.

After:

> Different clustering algorithms measure distances differently. The k-means clustering algorithm relies on the Pythagorean Theorem to measure distances. By contrast, the k-median clustering algorithm relies on the Manhattan Distance.

以勾股定理的定义开头，会让读者预期下一句继续讲定理。改后先说要比较的是聚类算法怎样度量距离，读者就能把后两句读成对照。如果实际文档要指导算法选择，还须核对所讨论的算法或实现具体采用什么距离度量。

#### 每段围绕一个问题

Prev:

> The Pythagorean Theorem states that the sum of the squares of both legs of a right triangle is equal to the square of the hypotenuse. The perimeter of a triangle is equal to the sum of the three sides. You can use the Pythagorean Theorem to measure diagonal distances. For example, if you know the length and width of a ping-pong table, you can use the Pythagorean Theorem to determine the diagonal distance. To calculate the perimeter of the ping-pong table, sum the length and the width, and then multiply that sum by 2.

After:

> The Pythagorean Theorem states that the sum of the squares of both legs of a right triangle is equal to the square of the hypotenuse. You can use the Pythagorean Theorem to measure diagonal distances. For example, if you know the length and width of a ping-pong table, you can use the Pythagorean Theorem to determine the diagonal distance.

首句正确定下了勾股定理这个主题。两句周长公式插进来后，读者需要判断周长是否是算对角线的中间步骤。删去这两句后，段落依次给出定理、用途和一个具体例子。

Prev:

> **Spreadsheets** provide a great way to organize data. Think of a spreadsheet as a table with rows and columns. Spreadsheets also provide mathematical functions, such as means and standard deviations. Each row holds details about one entity. Each column holds details about a particular parameter. For example, you can create a spreadsheet to organize data about different trees. Each row would represent a different type of tree. Each column would represent a different characteristic, such as the tree's height or the tree's spread.

After:

> **Spreadsheets** provide a great way to organize data. Think of a spreadsheet as a table with rows and columns. Each row holds details about one entity. Each column holds details about a particular parameter. For example, you can create a spreadsheet to organize data about different trees. Each row would represent a different type of tree. Each column would represent a different characteristic, such as the tree's height or the tree's spread.

这一段回答的是如何按行和列组织数据。均值和标准差是对数据做的运算，可以移到介绍计算功能的段落。这样读者可以顺着表格结构直接读到每行每列的含义，再把它对应到树的例子。

#### 段落长度由内容关系决定

三到五句话通常适合扫读。段落接近或超过七句时，检查是否可以按条件、结果或另一个独立问题分段。上面的电子表格改写即使删去了游离的句子，仍可在解释完行列后另起一段，让完整例子单独成段。连续的单句段落其实是并列事项时，可以改用列表。

#### 说清是什么、为什么和怎么用

> The garp() function returns the delta between a dataset's mean and median. Many people believe unquestioningly that a mean always holds the truth. However, a mean is easily influenced by a few very large or very small data points. Call garp() to help determine whether a few very large or very small data points are influencing the mean too much. A relatively small garp() value suggests that the mean is more meaningful than when the garp() value is relatively high.

首句交代函数返回什么。接下来的两句说明为什么要关心均值和中位数的差异。最后两句说明在什么情况下调用函数，以及怎样看待返回值。均值和中位数的差异只能作为检查线索。文档若要求读者按返回值作决定，应写出判断依据、阈值或后续需要核实的数据。

### 句子结构

- **让主句直接交代动作。** 写清谁在什么条件下做什么。用具体动词说明发生了什么，让执行者或触发因素作主语。只需交代状态或结果时，可以让受影响的对象作主语。执行者关系到下一步操作或判断时，明确写出是谁。
- **把条件和修饰语放在读者需要的位置。** 读者必须先判断一条指令是否适用时，先写条件或目标，再写动作。把修饰语放在被修饰的词旁边。一个代词可能指向多个对象时，直接写出对象名称。
- **每句推进一个主要意思。** 原因、条件或范围是读懂主句所需的一部分时，可以用从句交代。转去解释另一件事时，另起一句，写出自己的主语和动词。多项操作或选择独立可读时，可以用列表。必须依次执行的步骤用编号。
- **删减时保留原句的含义。** 可以把空泛的词组换成更准确的动词。改完再检查动作、触发条件、时序、范围和确定程度是否仍相同。例如，只能确认文档没有承诺某个行为时，写清保证范围。

有依据的结论直接陈述。读者有理由作出另一种解释，且两种解释会影响判断时，再交代辨别它们所需的依据。

#### 让读者按照文字出现的顺序理解句子

写完一句话后，按照词语出现的顺序重新阅读。检查读者在读到主语、动词、修饰语和并列项时，能否确定它们之间的关系。

如果读者要等到句末才能发现前面的理解有误，调整词序，重复能标明关系的词，或者把句子拆开。

Prev:

> PostgreSQL stores dates as days and times and timestamps as microseconds.

After:

> PostgreSQL stores dates as a number of days. It stores times and timestamps as a number of microseconds.

原句中的第一个 `and` 连接两个存储规则，第二个 `and` 连接两种使用相同单位的数据类型。读者读到 `days and times` 时，还不知道这里的两个名词分别属于不同的规则。

改写后，第二句重新写出主语和动词。读者在读到 `times and timestamps` 时，就能确定这两种数据类型共同使用后面的存储单位。

#### 用明确的主语和动词

遇到 `occur`、`happen` 或只接上泛泛说明的 `be`，检查是否能用更具体的动词。定义、身份和状态本来就需要系动词时，保留 `be`。

- Prev: The exception occurs when dividing by zero.
- After: Dividing by zero raises the exception.

改后直接交代什么触发异常。描述错误消息时，也可以写出哪个组件生成消息，再说明它会在什么条件下生成。

- Prev: This error message happens when...
- After: The system generates this error message when...

当 `be` 只用来引出做法，而句子的重点是执行者如何保证某个条件时，可以直接用表示动作的动词。

- Prev: We are very careful to ensure...
- After: We carefully ensure...

改后把 `ensure` 放到谓语位置。操作的具体保障仍须写清，例如系统检查了什么条件。

以下编译器示例适用于语法要求显式声明类型或以分号结束语句的场景。原句用 `happens` 或 `occur` 笼统报告错误。改写可以先写触发条件，再说明编译器会生成什么，也可以直接以触发因素作主语。

- Prev: When a variable declaration doesn't have a datatype, a compiler error happens.
- After: When a variable declaration doesn't specify a datatype, the compiler generates an error message.
- After: If you declare a variable but don't specify a datatype, the compiler generates an error message.

第一种改写用 `specify` 指明声明缺少的内容，并写出由编译器生成错误消息。第二种适合直接指导读者写代码，将声明和遗漏类型都写成读者执行的动作。

- Prev: Compiler errors occur when you leave off a semicolon at the end of a statement.
- After: Compilers issue errors when you omit a semicolon at the end of a statement.
- After: A missing semicolon at the end of a statement triggers compiler errors.

第一种改写以编译器作主语，方便读者知道诊断来自哪里。第二种把遗漏分号放在句首，适用于读者首先要定位错误原因的场景。

遇到以 `There is` 或 `There are` 开头的句子，先判断读者需要知道的是某物是否存在，还是某个实体做了什么。后者可以让实体直接作主语。动作的接收方藏在被动结构里时，也可以把接收方移到句首。

- Prev: There is a variable called `met_trick` that stores the current accuracy.
- After: A variable named `met_trick` stores the current accuracy.
- After: The `met_trick` variable stores the current accuracy.

首次介绍这个变量时，可以用 `A variable named` 引入。读者已经知道变量名，或文档正在说明该变量时，可以用 `The` 直接指向它。两种改写都让变量和它的作用出现在主句里。

- Prev: There are two disturbing facts about Perl you should know.
- After: You should know two disturbing facts about Perl.

这组例句演示如何把原来藏在后半句的读者和动作 `you should know` 移到句首。技术文档实际介绍兼容性或行为差异时，还要用具体事实说明它们对读者有什么影响。

- Prev: There is no guarantee that the updates will be received in sequential order.
- After: Clients might not receive the updates in sequential order.

如果文档要表达的是协议未承诺顺序，直接写协议的保证范围。如果要表达的是客户端实际可能乱序接收，就指出客户端和结果。改写时核对这两项含义，避免把契约的表述改成未经确认的运行行为。

- Prev: There is a lot of overlap between X and Y.
- After: X and Y overlap a lot.

描述两个对象的关系时，可以让它们共同作主语，并把抽象名词 `overlap` 改成直接表达关系的动词。重叠的具体范围会影响选择时，再说明哪些部分相同。

- Prev: There is no creator stack for the main thread.
- After: The main thread does not provide a creator stack.

告诉读者在哪里查不到信息时，把范围放到句首。这里的否定只适用于主线程，句子也明确写出了缺少的内容。

- Prev: There is a low-level, TensorFlow, Python interface to load a saved model.
- After: TensorFlow provides a low-level Python interface to load a saved model.

读者要找的是哪个框架提供什么接口。改后把 `TensorFlow` 从一串修饰语中提出来，让它作主语，再说明接口的语言、级别和用途。

- Prev: There is a sharding function named `distribute` that assigns keys.
- After: The `distribute` sharding function assigns keys.

读者需要根据名称找到函数并理解其职责时，把函数和动作放进主句。`assigns keys` 直接回答它做什么。

形容词和副词会影响操作或判断时，写出读者能核对的事实。声称设置某个选项会让程序更快时，说明测的是吞吐量还是延迟，再交代基线、工作负载和有依据的改善幅度。

- Prev: Setting this flag makes the application run screamingly fast.
- After: Setting this flag makes the application run 225-250% faster.

这组例子展示了如何把主观评价换成可查证的量化说法。正式文档还需要说明测的是哪项指标、百分比如何计算，以及在哪种负载和基线下测得。

#### 主动语态和被动语态

写步骤时，祈使句的隐含主语是读者。接下来若是服务端、客户端或最终用户执行动作，就明确写出新的主语。

- 推荐　Send a query to the service. The server sends an acknowledgment.
- 不推荐　The service is queried, and an acknowledgment is sent.
- 不推荐　The service is queried by you, and an acknowledgment is sent by the server.

推荐写法先用祈使句交代读者要发送查询，再用 `The server` 作主语交代响应动作。第一种被动写法省去了两项操作的执行者。第二种用 `by` 补出了两者，但读者要读到各分句末尾才知道是谁执行动作。

当一项必需操作和后续部署由读者完成时，可以在两处用 `you` 交代执行者。读者由此能确认防火墙配置是自己要完成的前提。

- 推荐　`You must configure the VPC firewall rules before you deploy the VM instance.`
- 不推荐　`Configuring the VPC firewall rules is required before deploying the VM instance.`

焦点是受影响的对象或操作结果时，可以用被动语态。下面三种情形分别说明它能保留什么信息。

- **突出对象或结果。** “The file is saved.” 适用于读者只需确认文件已保存的场景。
- **淡化执行者。** “Over 50 conflicts were found in the file.” 报告发现了多少冲突。“You created over 50 conflicts in the file.” 把焦点放在读者身上，并额外断定冲突由读者造成。
- **执行者与当前任务无关。** “The database was purged in January.” 适用于读者只需知道清理时间的场景。如果读者需要按执行者查日志或确定责任，就写出谁清理了数据库。

执行者尚未确认时，可以用被动句记录已观察到的结果。如果责任归属会改变排查路径，再说明目前缺少哪项信息，或给出读者用来识别执行者的证据。

#### 每句推进一件事

一句话需要好几个逗号，或反复用 `and`、`or`、`but` 连接几个意思时，检查读者是否要在同一句里同时记住多项动作、条件和结果。连接两项通常就够了，串起四项或更多时，检查能否拆成几句。

##### 把独立的意思分成几句

原句把时代背景、两门语言的时间和编程方式的变化放在一句里。句尾的 `which` 容易让人以为变化只来自刚提到的 Lisp。改后先讲时间和事件，再用 `Consequently` 标出总的结果。

> The late 1950s was a key era for programming languages because IBM introduced Fortran in 1957 and John McCarthy introduced Lisp the following year, which gave programmers both an iterative way of solving problems and a recursive way.

> The late 1950s was a key era for programming languages. IBM introduced Fortran in 1957. John McCarthy invented Lisp the following year. Consequently, by the late 1950s, programmers could solve problems iteratively or recursively.

解释一段语法的组成部分时，可以先交代整段结构的用途，再用单独的句子解释各部分。Bash 原例把三项职责都塞进 `in which` 引出的结构，读者需要同时记住各关键字及其作用。拆句后，每句只需辨认一个关键词及其作用。下面保留的是拆句练习的原文。用作 Bash 参考说明时，应进一步写明 `if` 根据条件命令的退出状态选择分支。

> In bash, use the if, then, and fi statements to implement a simple conditional branching block in which the if statement evaluates an expression, the then statement introduces a block of statements to run when the if expression is true, and the fi statement marks the end of the conditional branching block.

> In bash, use an if, then, and fi statement to implement a simple conditional branching block. The if statement evaluates an expression. The then statement introduces a block of statements to run when the if expression is true. The fi statement marks the end of the conditional branching block.

##### 删减空泛的词

空泛的动作名词可以换成具体动词，固定短语也可以缩短。例如，用 `now` 表示当前时间，用 `find` 表示找到位置，用 `can` 说明具备能力。

- Prev: An input value greater than 100 causes the triggering of logging.
- After: An input value greater than 100 triggers logging.

- Prev: This design document provides a detailed description of Project Frambus.
- After: This design document describes Project Frambus.

第一组把“造成触发”缩成 `triggers`，保留了阈值和结果。第二组用 `describes` 说明文档用途。如果“详细”会影响读者选择文档，例如同时有概览和完整设计，则仍应写清这一差别。

- Prev: In spite of the fact that Arnold writes buggy code, he writes error-free documentation.
- After: Although Arnold writes buggy code, he writes error-free documentation.
- After: Arnold writes buggy code. However, he writes error-free documentation.

`Although` 能直接引出让步关系。两项事实需要各自突出时可以拆句，用 `However` 保留转折。

- Prev: Changing the sentence from passive voice to active voice enhances the clarification of the key points.
- After: Changing the sentence from passive voice to active voice clarifies the key points.

`clarifies` 直接说明改写产生了什么效果。原句的 `enhances the clarification` 把同一个动作绕成了两层。

- Prev: Determine whether Rikona is able to write code in COBOL.
- After: Determine whether Rikona can code in COBOL.

`can code` 保留了要核实的能力，读者可以直接读到该能力涉及的语言。

- Prev: Frambus causes the production of bugs, which will be chronicled in logs by the LogGenerator method.
- After: Frambus produces bugs, which the LogGenerator method logs.

`produces` 和 `logs` 分别说明 Frambus 和 LogGenerator 做了什么。若原句的将来时表示记录功能尚未上线，改写时保留将来时或直接写明生效条件。

##### 决定从句是否留在同一句

> Python is an interpreted programming language, which was invented in 1991.

这里只看句法。主句介绍语言类型，`which` 从句补充时间背景。当前任务若只需要理解语言类型，可以省去时间。若时间是另一项要说明的事实，可以另起一句，并核对所指的是发明、实现还是发布的时间。

> I prefer to code in C++ because I like strong data typing.

`because` 从句直接回答为什么偏好 C++，可以留在同一句。同理，下面的 `which means that` 从句解释主句里的术语，仍然在推进同一个意思。实际解释语言执行模型时，要核对具体实现经过哪些步骤。

> Python is an interpreted language, which means that the language can execute source code directly.

- Prev: Bash is a modern shell scripting language that takes many of its features from KornShell 88, which was developed at Bell Labs.
- After: Bash is a modern shell scripting language that takes many of its features from KornShell 88. KornShell 88 was developed at Bell Labs.

第一个从句写出了 Bash 的功能来源，跟主句讨论的是同一件事。第二个从句转换了对象，开始讲 KornShell 88 的历史。把它另写成一句，读者就能直接看到由贝尔实验室开发的是 KornShell 88。

- Prev: Lisp is a programming language that relies on Polish prefix notation, which is one of the systems invented by the Polish logician Jan Łukasiewicz.
- After: Lisp is a programming language that relies on Polish prefix notation. The Polish logician Jan Łukasiewicz invented Polish prefix notation.

说明 Lisp 使用什么记法时，保留第一个 `that` 从句。后半句改讲记法的发明者，可以另起一句。文档只需要解释语法时，历史背景也可以省略。

> I don't want to say that Fortran is old, but only radiocarbon dating can determine its true age.

这个练习用了玩笑来展示宾语从句。`that Fortran is old` 写出 `say` 的内容，拆开后会使前半句失去宾语，也会改变原句语气。判断是否拆句，应看从句承担什么作用。

##### 把内嵌的步骤或选项改成列表

必须按顺序执行的动作使用编号。可以任选其一的办法或普通并列项使用项目符号。需要按相同维度对照几项信息时，用表格让读者能逐项对齐。
需要连贯读完条件、因果或取舍才能理解时，在对应事项下用正文说明。

选择文字、图示或交互形式时，权衡对理解的帮助与制作、阅读和操作成本。关系或结构用图示更清楚时用图示，需要通过调整条件观察变化时用交互形式。

> To alter the usual flow of a loop, you may use either a **break** statement (which hops you out of the current loop) or a **continue** statement (which skips past the remainder of the current iteration of the current loop).

这个句子提供了两个选择，还分别说明了它们的效果。改写时用一句话说明读者要在两项中选择，再让每一项只介绍一种操作。

> To alter the usual flow of a loop, call one of the following statements:
>
> - `break`, which hops you out of the current loop.
> - `continue`, which skips past the remainder of the current iteration of the current loop.

下面的虚构安装场景说明什么时候用编号列表。原句要读者从同一句里找出五项动作，并记住配置的变量及路径。拆成步骤后，每一步以动作开头，配置细节放在实际使用它们的那一步。

> To get started with the Frambus app, you must first find the app at a suitable store, pay for it using a valid credit or debit card, download it, configure it by assigning a value for the `Foo` variable in the `/etc/Frambus` file, and then run it by saying the magic word twice.

> Take the following steps to get started with the Frambus app:
>
> 1. Find the app at a suitable store.
> 2. Pay for the app using a valid credit or debit card.
> 3. Download the app.
> 4. Configure the app by assigning a value for the Foo variable in the /etc/Frambus file.
> 5. Run the app by saying the magic word twice.

介绍两个相关项目的历史时，可以用项目符号把人名、项目名和日期一一对应，再用一句话交代兼容关系。改后读者不用从多层括号和关系从句中判断哪个年份和哪位开发者对应哪个 shell。

> KornShell was invented by David Korn in 1983, then a computer scientist at Bell Labs, as a superset of features, enhancements, and improvements over the Bourne Shell (which it was backwards compatible with), which was invented by Stephen Bourne in 1977 who was also a computer scientist at Bell Labs.

> The following two Bell Labs computer scientists invented popular shells:
>
> - Stephen Bourne invented the Bourne Shell in 1977.
> - David Korn invented the KornShell in 1983.
>
> The KornShell is a backwards-compatible superset of the Bourne Shell, containing many improvements over the older shell.

### 中文写作

让动词直接说明动作。动作名词本身就能作动词时，省去只起支撑作用的“进行”“作出”。说明性质时，直接写清具体性质。上下文已经说清动作由谁执行时，可以省去重复的主语。责任归属会影响下一步操作时，写明执行者。

长修饰语让读者迟迟读不到中心词时，先交代对象，再用短句说明条件或补充特征。连用几个“的”使修饰范围不清时，先分辨各词修饰什么，再决定用短语还是分句。

同类项可以直接并列。动作有先后、转折或因果关系时，用能说明该关系的词。删去重复交代的数量、范围或结果，保留会改变读者理解或操作的限定。

让读者尽早知道句子说的是谁、发生了什么。以下例句取自技术文档中的常见场景，按余光中《怎样改进英式中文？——论中文的常态与变态》指出的句法问题展开。

#### 动作、状态和数量

**把动作写成抽象名词。** 能直接说什么发生了变化，就用短句写出变化。

- Prev: 请求量的突然增加拖慢了查询。
- After: 请求量突然增加，拖慢了查询。

前一句把“增加”包在主语里，读者要先读完“请求量的突然增加”，才看见它造成了什么后果。后一句先交代发生的事，再说它怎样影响查询。

**用“进行”“作出”搭配动作名词。** 名词本身就能当动词时，让它直接带出对象。

- Prev: 系统对上传的文件进行了校验。
- After: 系统校验了上传的文件。

读到“进行了”，读者还不知道系统做了什么，要等到最后才看到“校验”。改后，“校验”紧跟主语，读者立即知道系统执行了什么操作、操作针对什么对象。

**用抽象名词包装普通性质。** 如果一句话只想说明某件事容易、困难或常见，就直接写出这个性质。

- Prev: 这份迁移指南具有较高的可读性。
- After: 这份迁移指南容易读懂。

“具有较高的可读性”听起来像一项评估结果，却没有交代按什么尺度评估。改后直接说明读者可以期待什么。若正文确实在报告一项定义过的可读性指标，就写出指标和结果。

**重复标记复数。** 数量已由“所有”“各”或具体数字交代时，省去重复的“们”。

- Prev: 请通知所有管理员们。
- After: 请通知所有管理员。

“所有”已经划定通知范围。“们”又标了一次数量，读者依靠的仍是“所有”才能知道该通知谁。

**把普通归类写成“作为……之一”。** 先写对象，再交代身份或类别。确实需要指明它是某个有限集合中的一员时，保留“之一”。

- Prev: 作为常用的排查手段之一，查看错误日志可以帮助你找到失败的步骤。
- After: 查看错误日志是常用的排查手段，可以帮助你找到失败的步骤。

前一句先宣布它属于一组手段，读者到逗号后才知道是哪种手段。后一句开头就给出可执行的动作，接着说明它能查到什么。

**用“最……之一”制造含糊的排序。** 确实有比较标准和排名时，说明比较范围和依据。只想指出一项值得注意的性质时，把性质写出来。

- Prev: 这项配置是最常见的查询超时原因之一。
- After: 这项配置是查询超时的常见原因。

前一句让读者以为有一个按发生频率排出的名单，却没有说明名单来自哪些观察。改后直接给出已有依据支持的判断。如果已经统计了事故，就可以写明统计范围以及这项配置出现的次数。

#### 连接词和介词

**用“和”“及”“以及”包办不同关系。** 并列事项可以直接列举。动作之间有先后、转折或递进时，用能说清该关系的词。

- Prev: 客户端保存草稿以及关闭编辑窗口。
- After: 客户端先保存草稿，再关闭编辑窗口。

“以及”只表明会做两件事。读者关心草稿会不会丢时，还得猜保存和关闭的顺序。改后把顺序写明，也就交代了窗口关闭前会发生什么。

**用“关于”“有关”绕开动词的直接宾语。** 动词已经能直接带出主题时，把主题放在动词后。

- Prev: 这一节说明有关访问密钥轮换的问题。
- After: 这一节说明如何轮换访问密钥。

“有关……的问题”把范围放得很宽，读者可能以为这一节讲的是故障或注意事项。这里要介绍的是操作方法，“如何轮换”让读者在打开这一节前就知道能查到什么。

**把原因同时接到“由于”和“使得”上。** 让原因直接作主语，或让“由于”引出的原因修饰一条完整的结果句。

- Prev: 由于磁盘空间不足，使得备份中止。
- After: 由于磁盘空间不足，备份中止了。

前半句已经把“磁盘空间不足”处理成原因状语，后半句的“使得”却还需要一个主语。改后以“备份”为结果句的主语，读者能直接分辨什么是原因、什么中止了。

#### 修饰语和语态

**用“地”把整串动作塞进修饰语。** 如果前置成分交代的是另一件事，把它写成分句，并按实际顺序排列。

- Prev: 值班员反复核对各项指标并确认没有异常地恢复了流量。
- After: 值班员反复核对各项指标，确认没有异常后恢复了流量。

前一句把核对和确认都挂在“恢复”前面，读者得等到句末才知道值班员最终做了什么。改后，“确认没有异常后”还写清了恢复流量的前提。

**用“成功地”重复动词已经说明的结果。** 如果动词本身表示动作已经完成，就直接报告结果。需要区分尝试、完成和通过验收时，写明实际达到的状态。

- Prev: 系统成功地完成了索引重建。
- After: 系统完成了索引重建。

“完成”已经交代重建做完了。“成功地”没有说明是否还检查了索引能不能用。如果查过，可以另写检查结果。

**连用几个“的”，让修饰关系难以辨认。** 先找出每个修饰语修饰谁。能直接说出对象之间的关系时，用动词把它们连起来。

- Prev: 请检查网关的昨晚的超时的日志。
- After: 请检查网关昨晚记录的超时日志。

前一句里，“昨晚”可能说的是超时发生的时间，也可能说的是日志记录的时间。假如要按记录时间查找，改后把“昨晚”放到“记录”前，把“超时”留给“日志”，读者就知道该用哪个时间筛选。

**把过长的限定全部放在名词前。** 如果读者要等到修饰语末尾才知道对象是什么，先说对象，再用短句写清筛选条件。

- Prev: 删除在测试环境中创建、连续三十天未被调用且未分配给任何服务的 API 密钥。
- After: 检查测试环境中创建的 API 密钥。只删除连续三十天未被调用、也未分配给任何服务的密钥。

前一句要读到末尾才知道三个条件都在筛选密钥。改后，先圈出要检查的范围，再交代两项删除条件必须同时成立。

**套用“被”字句，藏起读者需要知道的执行者。** 责任归属会影响排查或下一步操作时，直接写出谁执行了动作。只需交代状态时，可以写“请求已取消”。

- Prev: 请求被取消了。
- After: 客户端取消了请求。

前一句只交代结果。排查时，读者仍要判断是客户端主动取消，还是服务端中止。已确认是客户端发起取消时，改后的句子能直接指明应该从哪一端查起。

### 术语与缩写

同一概念沿用同一名称和大小写，不同概念用可区分的名称。读者可能不熟悉的术语，在首次需要时给出定义或指向适用的已有解释。使用简称时，先交代它和全称的对应关系，后文沿用已选的名称。
两个术语的区别会改变理解或操作时，保留原名并解释区别。

比较英文技术用词时，参阅[通用英文技术用词](#通用英文技术用词)。其中列出容易混淆的动作、状态、数量和技术术语，并说明各写法的适用条件。项目已有术语、界面原文和代码标识符沿用现有拼写。

#### 定义陌生术语

同一个词在本领域有特定含义时，确认读者能否从上下文辨认。需要解释的新术语较多时，可以集中放入词汇表，并在正文首次用到时指向相应条目。

突然换用近义词会让读者猜测是否引入了另一个概念，也可能让译者为同一对象选用不同译名。全称太长、正文又会反复提及时，可以引入简称。

Prev:

> Protocol Buffers provide their own definition language. The service uses protobufs to represent requests and responses.

After:

> **Protocol Buffers** (or **protobufs** for short) provide their own definition language. The service uses protobufs to represent requests and responses.

前一段直接从 `Protocol Buffers` 换成 `protobufs`，不熟悉这项技术的读者得猜两者是否相同。后一段在首句交代简称，后文介绍请求和响应时，读者就知道 `protobufs` 指的是同一项技术。

#### 决定是否使用缩写

缩写让文字变短，但读者刚认识它时要先在心里还原全称。术语只出现一两次，或与文档的主要任务关系不大时，通常直接写全称。全称明显更长、术语又会反复出现时，才值得引入读者尚不熟悉的缩写。读者已经熟悉的 `API`、`PDF`、`HTML`、`USB` 等形式通常可以直接使用。面向初学者解释概念时，再按需展开或说明用途。

- 推荐　The internet of things (IoT) service can even be used for connecting to sensors in low Earth orbit.
- 不推荐　The IoT (internet of things) service can even be used for connecting to sensors in LEO (low Earth orbit).

这篇文档的主题是物联网，有理由引入 `IoT`。低地球轨道只是一个应用场景，直接写 `low Earth orbit` 就够了。

Prev:

> The pipeline uses MapReduce to aggregate counts from multiple input files. The MR job writes one total per key.

后文反复使用缩写时

> The pipeline uses MapReduce (MR) to aggregate counts from multiple input files. The MR job writes one total per key.

全文只提到两次时

> The pipeline uses MapReduce to aggregate counts from multiple input files. The MapReduce job writes one total per key.

原写法突然引入 `MR`，读者得判断它是不是前一句的 MapReduce。后文反复使用缩写时，在首次提到全称时定义它。术语只在这两句出现时，两处都写全称，读者可以沿用刚读过的名称。

#### 引入和书写英文缩写

决定使用读者不熟悉的缩写后，第一次写全称，紧接着在括号内给出缩写。标题中需要用缩写时，可以在随后的首段展开。单独查阅的小节也要在读者首次需要时交代全称。后续沿用缩写。缩写是读者查找该术语时使用的名称时，也可以把它写进链接文字。

供人工或机器翻译的文档，尤其要给陌生的缩写补上全称和领域上下文。优先使用 `USB` 等跨地区读者熟悉的形式，以及项目术语表中已定义的缩写。业务术语确实需要缩写而译者没有现成的定义时，先把全称和含义交代清楚。

> This guide is for engineers who are new to **Time-Sensitive Networking** (**TSN**) or need to configure TSN switches.

这句先给出全称和缩写。在同一句里提到要配置的交换机时，就可以直接用 `TSN` 作修饰语。

> If no cache entry exists, the Mixer calls the **OttoGroup Server** (**OGS**) to fetch Ottos for the request. The OGS is a repository that holds all servable Ottos. The OGS is organized in a logical tree structure, with a root node and two levels of leaf nodes. The OGS root forwards the request to the leaves and collects the responses.

这一段在服务第一次参与调用时给出全称和缩写。后面介绍服务职责、数据结构和请求流转时，始终用 `OGS`，读者不必重新匹配名称。示例用粗体标出首次定义。是否加粗或用斜体，沿用同一文档的格式约定。

- 推荐　Establish *Border Gateway Protocol* (*BGP*) sessions using a router on the peer network.
- 不推荐　Establish *Border Gateway Protocol* (BGP) sessions using a router on the peer network.

上例采用全称和缩写都用斜体的约定。全称仍按它作为普通术语或专名时的惯例处理大小写。缩写用大写字母本身不会改变全称的拼写。

- 推荐　`data manipulation language (DML)`
- 不推荐　`Data Manipulation Language (DML)`

按发音区分哪些字母组合按词读，哪些逐个字母读，例如 `NATO` 和 `CIA`。两类首字母缩写都省去缩写点。截短形式沿用惯例，例如 `Dr.` 有缩写点，日期和时间按各自约定书写，国家、美国州名及 `DC` 等地名缩写省去缩写点。`app`、`demo`、`sync` 等是可以直接当词读的短形式，也省去缩写点。冠词 `a` 或 `an` 取决于读者通常怎样读开头的音。逐字母读 `SAP` 时，首字母读音以元音开头，用 `an SAP`。

> This is a demo version of the product.

说出这个句子时，通常直接把 `demo` 当作一个词读。它采用普通单词的写法。原材料用 `a SQL` 和 `a FHIR` 展示开头按辅音读时的冠词。如果项目读者通常逐字母读 `SQL`，首音是元音，按读法写 `an SQL`。

在正文中用 `that is` 和 `for example`，让读者立即看出后文是在解释还是举例。用 `approximately` 等常见的完整单词，并把 `10x` 之类的正文表达写成 `10 times`。遇到 `etc.` 时，按用途决定列全项目，还是用 `such as` 标出代表性例子。把网络简写换成读者需要知道的信息。技术缩写出现在动作里时，用动词写清操作，再交代所用协议或工具。

- 推荐　Updating the software made throughput 10 times faster.
- 不推荐　Updating the software made throughput 10x faster.

- 推荐　Use SSH to log in to your remote shell.
- 不推荐　Then ssh into your remote shell.

### 源文件换行

遵循项目的行宽和格式化约定。需要手动换行时，优先在完整句子之间断行。

## 修改已有稿件

按用户要求确定可改的范围。润色保留作者的原意、事实、内容范围、结构、详略和已经通顺的措辞。重写可以按读者的问题重新组织全文。交付可直接使用的完整稿件或指定片段。

在同一阅读或调用场景下对照原文与改稿，核对读者能否同样直接地理解行为、对象和条件。保留原文已经表达清楚的关系，不因精简或润色让读者重新推断，也不重新引入用户反馈已经消除的歧义。后续相关改写继续沿用反馈已经明确的判断标准。

只要求润色时，先给正文。若读者缺少影响理解的背景，在正文之外给出建议补充的具体措辞和理由，由用户决定是否采用。

读者指出理解困难时，结合原问题和追问，找出读者从哪一步开始无法推导结论，或从哪句话开始产生了不同的理解。在相应位置补足推理或改写造成误读的表达。

## 英文写作

### 代词

#### 写清代词指向的对象

读者读到代词时，应当能从前文确定它指的是谁或什么。先写出指代对象，再把代词放在离它较近的位置。
对象尚未写明、相隔太远，或前文有几个对象都可能是代词所指时，直接写出对象名称。尤其要留意指代对象和代词之间新出现的名词。

界面字符串可能被单独交给译者。提示、标签或错误消息若依赖上一条文字才能确定代词指向，就把对象名称写进当前字符串。

用 `this` 或 `that` 概括前文时，先分清结论取决于哪个动作、哪个结果，还是两者共同作用。
可以用具体的名词替换代词，也可以在代词后补上名词。

> Running the process configures permissions and generates a user ID. **This** lets users authenticate to the app.

这里的 `This` 可能指用户 ID、权限配置，也可能指两者共同作用。按实际条件选用下面的完整句子。

- This user ID lets users authenticate.
- The process of configuring permissions lets users authenticate.
- The combination of permissions and a user ID lets users authenticate.

> You may import Carambola data via your configuration file or dynamically at run time. This may be a security risk.

这里的 `This` 有三种可能的含义：通过配置文件导入、在运行时动态导入，或两种导入方式都有风险。

如果只有在运行时动态导入才有这项风险，可以写成：

> Importing Carambola data dynamically at run time might pose a security risk.
> Importing Carambola data through your configuration file avoids this risk.

这样读者就能判断改用配置文件能否避开这项风险。

> Python is interpreted, while C++ is compiled. **It** supports object-oriented programming.

相邻两种语言都可能是 `It` 指的对象。如果这里只介绍 Python 的特性，就写 `Python supports object-oriented programming.`。读者随即知道这句话介绍的是哪门语言。

> Be careful when using Frambus or Carambola with HoobyScooby or BoiseFram because a bug in **their** import code may cause imports to fail.

这条提醒列出了四个虚构产品。`their` 让读者无法确认哪一个产品或组合受影响。改写时写出有缺陷的组件及触发它的组合。只有各个列出的组合都受影响时，才用全称范围描述。

说明在字段里输入文字后什么保持不变时，`it` 可能指文字，也可能指字段。重复 `the text`，读者就知道保持不变的是文字。

- 推荐　`If you type text in the field, the text doesn't change.`
- 不推荐　`If you type text in the field, it doesn't change.`

指代也可能跨句产生歧义。第一句提到了函数名、函数和脚本。第二句以 `The name` 为主语，就能说明省略括号和参数是对函数名的要求。

- 推荐　`The name of the function to execute in the given script. The name does not include parentheses or parameters.`
- 不推荐　`The name of the function to execute in the given script. It does not include parentheses or parameters.`

用 `this` 或 `these` 承接上文时，可以紧跟一个名词，点明指的是要设置的值，还是前面介绍的方法。

- 推荐　`Set this value to true.`
- 不推荐　`Set this to true.`

- 推荐　`These approaches are your best options.`
- 不推荐　`These are your best options.`

> Aparna and Phil share responsibilities with Maysam and Karan and they are next on call.

交接说明中，`they` 可能指第一组、第二组或四人全体。上下文如果用单数 `they` 指其中某个人，也会有另一种读法。改写时把下一班实际值守者的姓名写出来，让读者知道该找谁。

#### 性别中立的代词

英文泛指一个人，或不知道某个人使用什么代词时，用单数 `they`。随句中成分选用 `they`、`them` 或 `their`。用性别特定的代词称呼某个具体的人时，采用对方使用的代词。泛指时，避免把 `he`、`him`、`his`、`she` 或 `her` 当通用代词，也避免用 `he/she`、`(s)he` 之类的组合形式。

单数 `they` 已沿用很久。简·奥斯汀的作品中就有用例，《华盛顿邮报》也在 2015 年将其纳入风格指南。

#### 可以省略的 `that` 和 `which`

英文有时允许省略引导从句的词。保留 `that` 或 `which` 可以标出从句从哪里开始，以及它修饰哪个对象。省略后容易误读时，把它写出来。

告诉读者右键点击哪个链接时，`that` 标出从句的起点。读者随即知道，后面的词限定了要点击的链接。

- 推荐　`Right-click the link that you want to open.`
- 不推荐　`Right-click the link you want to open.`

提到其他选项参数时，`which are` 引出对这些参数的补充说明，交代读者可以在哪里了解它们。

- 推荐　`You can use other option parameters, which are described in the following section.`
- 不推荐　`You can use other option parameters, described in the following section.`

引出宾语从句时也要留意 `that`。如果省略后读者容易先把从句主语读成主句宾语，就保留它。英文内容需要翻译时，按[本地化要求](references/english-localization.md#为译文保留上下文)保留标出从句边界的词。

- `Inspect the database to verify that all tables, data, and relationships were correctly migrated.` 中，`that` 标出要核实的是后面整件事。
- `Select the checkbox of each folder that you want to sync with your desktop.` 中，`that` 引出的从句限定的是文件夹，读者据此决定勾选哪些复选框。

- 推荐　`You can programmatically update the rules that you previously defined.`
- 不推荐　`You can programmatically update the rules you previously defined.`

保留 `that`，能在读到 `the rules` 后立即看出下一部分是在限定规则，更新范围是此前定义过的规则。

#### 开发者文档中的人称

英文开发者文档可以直接对读者说话时，用第二人称 `you`。文档读者正在开发软件，而句子说的是使用该软件的人时，写明这是软件的用户。

通常省去第一人称 `I`、`we`、`us`、`our` 和 `ours`。以下情形适合保留第一人称。

- FAQ 的提问可以用读者自己的口吻。回答直接面向读者，用 `you` 或祈使句。
- 作者在文档中以个人身份发表评论时，可以用 `I`，让读者知道判断或经历来自谁。
- 代表某个组织发言时，先写出组织名称，再用 `we` 指代该组织。下面的第一句写明了提出建议的店家，读者就知道第二句的 `We` 指谁。

  `Example Pet Store recommends that you feed your aardvark Standardized Aardvark Treats. We cannot guarantee the happiness of your aardvark otherwise.`

  同样的规则适用于机构提出建议时的 `We recommend ...`。机构身份在所在页面上不清楚时，直接写出机构名称。

#### 用关系代词区分限定范围和补充说明

按美式英语技术文档的惯例，先判断从句是否用来确定所指的是哪一个对象或哪一组对象。限制性从句帮读者缩小范围，用 `that` 引出，前面不加逗号。非限制性从句为已经确定的对象补充说明，用 `which` 引出，并用逗号与主句隔开。限定的是人时，可以用 `who`。

- `The echidna that has a long snout is furry.` 读者根据长吻这一特征确定句子说的是哪只针鼹。主句说明那只针鼹有毛。
- `The echidna, which has a long snout, is furry.` 这里泛指针鼹这一类动物。主句说针鼹有毛，逗号内的从句顺带说明针鼹有长吻。

- Python is an interpreted language, **which** Guido van Rossum invented.
- Fortran is perfect for mathematical calculations **that** don't involve linear algebra.

Python 例句的 `which` 从句补充作者信息，删去后主句仍然在描述同一种语言。Fortran 例句的 `that` 从句限定评价涉及哪些计算，删去后就会扩大评价范围。朗读时的停顿可以帮助检查逗号，最终仍要按从句是否限定对象来判断。这组例句展示限定范围的差异，写技术建议时仍需为评价给出依据。

`whose` 可以引出所属关系，先行词可以是人、动物或事物。`Examine the variables whose values are set at compile time.` 中，`whose` 将变量与各自的值联系起来，限定只检查那些在编译时设定了值的变量。

### 句法和修饰范围

保留能标出名词短语的冠词。冠词帮助读者确定哪个词是名词，哪些词在修饰它。

- `Empty the container.` 中，`the container` 是动作的宾语，`Empty` 是动词。
- `The empty container` 中，`The` 引出整个名词短语，`empty` 是修饰 `container` 的形容词。

形容词和副词放在被修饰的词旁边。尤其要检查 `only` 的位置，确认它限制的是预期的动作、对象或条件。

- 推荐　`Request only one token.`
- 推荐　`Request no more than one token.`
- 不推荐　`Only request one token.`

第一条紧挨数量写 `only`，第二条适用于只需写出数量上限的情况。第三条里的 `only` 容易读成对动作的限制，即只发出请求，省去其他动作。

一串修饰语堆在名词前面时，可以把较长的修饰语移到名词后，用从句交代它与名词的关系。名词前有三个或更多名词充当修饰语时，也可以把有独立含义的地点、用途或条件移到后面。

- 推荐　`Your migration will proceed more smoothly if you have a project plan that's well thought out.`
- 不推荐　`With an extremely well thought-out Windows migration project plan, your migration will go more smoothly.`

长修饰语移到 `plan` 后，读者先知道需要一份计划，再了解计划应具备什么条件。另一个常见歧义是读者无法判断多个环境修饰语各自属于哪个对象。

- 推荐　`A cloud-native DevSecOps pipeline in a hybrid environment`
- 不推荐　`A hybrid cloud-native DevSecOps pipeline`

把 `in a hybrid environment` 放到后面，明确 `hybrid` 描述的是环境，`cloud-native` 描述的是流水线。

保留能标明句法关系的词。并列条件容易被读成一个整体时，在各条件前重复 `if`。共用一个名词容易让读者误判修饰范围时，在每一项写出完整术语。用一个关系从句描述对象的几项属性时，可以重复关系代词，让读者看到每一项都修饰同一个对象。

- 推荐　`If the VM has started and if you're able to connect...`
- 不推荐　`If the VM has started and you're able to connect...`

重复 `if`，让读者识别出要分别确认虚拟机已经启动，以及当前能够连接。

- 推荐　`The resource hierarchy design creates both IAM segmentation and network segmentation by default.`
- 不推荐　`The resource hierarchy design creates both IAM and network segmentation by default.`

重复 `segmentation`，让读者看到 `IAM segmentation` 和 `network segmentation` 是两项配置。省略时，读者可能先把 `IAM` 理解为独立的一项，或将两个词理解成同一项分段设置的修饰语。

- 推荐　An egress rule whose action is `allow`, whose destination is `0.0.0.0/0`, and whose priority is the lowest possible (`65535`).
- 不推荐　An egress rule whose action is `allow`, destination is `0.0.0.0/0`, and priority is the lowest possible (`65535`).

这里重复 `whose`，让动作、目标地址和优先级都明确归属于同一条出站规则。

条件、步骤或数量范围的边界需要提示时，保留 `then`、`and then` 或 `of`。引出从句的词见上面的「可以省略的 `that` 和 `which`」。

- 推荐　`If the attribute key is not found, then the default value is returned.`
- 不推荐　`If the attribute key is not found, the default value is returned.`

- 推荐　`This document is intended for data engineers and assumes that you have the following knowledge:`
- 不推荐　`This document is intended for data engineers and assumes you have the following knowledge:`

- 推荐　`Start the profiler, and then run the app.`
- 不推荐　`Start the profiler, then run the app.`

- 推荐　`Identify all of the datasets.`
- 不推荐　`Identify all the datasets.`

条件句中的 `then` 标出结果从哪里开始。介绍预备知识时，`assumes that` 标出假定条件的起点，读者可以直接读到文档预期他们掌握什么。`and then` 表明运行应用是启动分析器之后的动作。`of` 让数量词所限定的集合更容易辨认。这些词在有助于辨认句法关系时保留。

按[取舍信息](#取舍信息)判断需要强调某项也在适用范围内时，可用 `, including …` 点明这一项。

- 推荐　`All matters arising under this agreement, including tort claims, are governed by New York law.`
- 不推荐　`All ground support equipment designs shall comply with the requirements of KSC-DE-512-SM, including designs of fluid systems.`

第一句用 `including tort claims` 消除侵权请求是否属于协议项下事项的疑问，明确纽约州法律也适用于此类请求。第二句的 `all ground support equipment designs` 已涵盖流体系统设计，删去 `including designs of fluid systems` 后，合规要求的适用范围仍然清楚。

#### 区分分词的作用

以 `-ing` 结尾的词可能是动词、形容词或名词。以 `-ed` 结尾的词可能是修饰语，也可能是动词短语的一部分。词性或修饰范围可能被误判时，调整句子结构或补上能标明其作用的词。

- `This guide describes how to set up database replication.` 中，`how to` 写明文档会讲操作方法。`This guide describes setting up database replication.` 只点出文档主题，读者还需要判断正文会讲配置步骤还是一般原理。
- 用 `a`、`an`、`the` 或 `this` 等限定词标出名词短语的边界。例如，`They have an added functionality.` 中的 `an` 标出名词短语的起点，`added` 修饰 `functionality`。
- 用 `be` 的适当形式补全谓语。例如，`Configure limits for the backup that are based on the amount of storage space available.` 中的 `are` 与复数 `limits` 呼应，表明由可用空间决定的是限制。
- 拆成两句，在第二句重提所指对象。例如，`Configure limits for the backup. These limits should be based on the amount of storage space available.` 这里的原例用 `should` 来展示拆句。如果可用空间是计算限制的硬性依据，下一条的祈使句能直接写明要求。
- 把容易误读的分词改写成明确的动作。例如，`Configure limits for the backup. Base the limits on the amount of storage space available.`

### 面向本地化的英文写作

需要面向跨地区读者撰写英文文档或准备译文时，参阅[面向本地化的英文写作](references/english-localization.md)。

### 通用英文技术用词

根据开发者文档词表中的通用条目整理。先确定句子要交代的动作、条件或结果，再选择对应的词。引用界面标签、命令、代码标识符和正式名称时，保留它们在产品中的拼写。定义、缩写的首次展开和同一概念的统一命名见[术语与缩写](#术语与缩写)。

#### 条件、关系与可能性

- **`as`、`since`、`while`、`once`。** 表示原因时用 `because`，表示两个动作的先后时用 `after`。表达两个动作同时发生时可以用 `while`，表达让步时用 `although`。当 `since` 表示时间起点时，写清起点。这样读者能判断该词表达的是原因、时序还是语义转折。
- **`if`、`whether`。** 触发条件用 `if`。句子讨论某个判断是否成立，或读者需要判断两个结果中的哪一个成立时，按需用 `whether` 明确这个判断。操作的条件和目标放在动作前，需要标出结果起点时保留 `then`。
- **`and/or`、`each`、`either`、`neither`。** 两项中任选其一，或允许同时选择两项时，把允许的组合写清楚。用 `each` 说明操作分别作用于每一项，称呼包含全部项目的单个清单时可以用 `a list of all the items`。`either` 和 `neither` 通常用于两项，保持两侧句式平行。三个或更多选择适合列出可选项，并写明是否允许多选。

- 推荐　Do either option 1 or option 2.
- 推荐　Either do option 1 or do option 2.
- 不推荐　Either do option 1 or option 2.

第一句把两个选项放在同一个动词后面。第二句用两个结构相同的动作。第三句把完整动作和仅有名称的选项并在一起，读者要补出第二项的动词。
- **`can`。** 表示当前能力、许可或可选操作，也可表示某类操作可能产生的结果。
- **`could`。** 可用于讨论假设方案。使用时写清方案成立的条件。
- **`may`。** 可用于表示正式政策或法律条款中的许可。
- **`might`。** 表示某次操作的结果尚不确定。也可以直接写明已知的触发条件。
- **`will`、`would`。** 描述产品在当前条件下的既定行为时，通常用现在时。预测、未来计划或假设情形有独立含义时，写清时间或假设，避免读者把预测当作现有产品保证。
- **`between`、`among`。** 讨论两个或更多可区分的对象之间的关系时，用 `between`。讨论一组成员共同分享某物或组内分布时，用 `among`。

> JavaScript introduces dependencies between the DOM, the CSSOM, and JavaScript execution.

这里分别指出三个有关联的对象，所以有三个对象也可以用 `between`。说一组客户端共享服务时，用 `among` 表达组内共享。

- 推荐　You can share services among multiple clients.
- 不推荐　You can share services between multiple clients.

**`using`、`with`。** 方法和对象的修饰关系容易混淆时，用 `by using` 表明读者采用的方法，用 `that use` 表明对象自身具备的性质。比如，`Filter the IAM roles using custom permissions.` 可能是让读者用自定义权限过滤，也可能是让读者筛出使用自定义权限的角色。先确定实际操作，再选择相应结构。

#### 具体措辞和举例

同义且同样准确时，用常见词。用 `start` 或 `begin` 表示开始，用 `so` 表示结果，用 `use` 表示使用。`a number of` 可以按实际数量改为 `some` 或 `many`。多词动词有同样自然的单词写法时，也可以缩短。沿用 `set up`、`log in`、`sign in` 等读者熟悉、能准确描述操作的表达。

- 推荐　`This document uses the following terms:`
- 不推荐　`This document makes use of the following terms:`

`uses` 已能说明文档会使用这些术语。技术动词有特定含义时，保留它。例如，`Cloud Spanner utilizes up to 100% of the available CPU resources.` 用 `utilizes` 描述资源利用，百分比也交代了说的是哪种“使用”。

- **`access`、`actionable`、`functionality`。** 把宽泛的动词和名词落实到操作或能力。权限允许查看或编辑时，直接写 `view` 或 `edit`。说某条信息可操作时，可以说明读者能据此配置什么或修复什么。`functionality` 确实指一组功能时可以保留。描述单项能力时，写出具体功能。
- **`use`、`utilize`、`utilization`。** 普通的使用写 `use`。描述 CPU 或其他资源的利用率时，使用指标本身的名称，并在需要时交代读数的含义和单位。

- 推荐　To distribute network traffic, use a load balancer.
- 不推荐　To distribute network traffic, utilize a load balancer.

> When CPU utilization exceeds 75%, the autoscaler adds more CPU resources.

负载均衡例句只需要说用哪个工具。自动扩缩容例句里的 `CPU utilization` 则是触发阈值所用的指标。

- **`such as`、`for example`、`etc.`。** 只列举部分情况时，用 `such as` 或 `for example` 表明例子的性质。已有非穷举提示时，省去句尾的 `etc.` 或 `and so on`。需要读者核对所有允许值或错误条件时，列出完整范围。`for example` 后用逗号隔开例子。

- 推荐　Your app might experience problems such as instability or high latency.
- 不推荐　Your app might experience instability, high latency, and so on.

“such as” 紧跟在 `problems` 后面，明确后面列出的是问题的例子。写输入格式时，也可以用括号把有效示例放在该格式后面。

> Enter a six-digit hex number (for example, 228B22), and then click OK.

#### 操作步骤和界面控件

- **`click`、`tap`、`press`、`select`。** 鼠标激活可用 `click`，触屏激活用 `tap`，键盘键或实体按钮用 `press`。在多个选项里选出一项时，可用 `select` 表达选择本身。覆盖多种输入设备时，优先描述读者要完成的操作，必要时再提供具体输入方式。
- **`click on`、`click in`。** 点击按钮、链接和列表项时，`click` 直接接控件名。需要让某个区域获得焦点时可以用 `click in`，例如让读者在窗口内点击。右键、左键和双击写作 `right-click`、`left-click` 和 `double-click`。

- 推荐　Click **OK**.
- 不推荐　Click on **OK**.

- **`select`、`clear`、`deselect`。** 复选框写 `select` 或 `clear`，让读者知道要改变勾选状态。撤销对文本或对象的选中时，可以用 `deselect`。清空文本框时，应写出要清除的内容，避免把动作误解成取消选择。

- 推荐　Select Automatically check for updates.
- 不推荐　Check Automatically check for updates.

第一个 `Select` 表达勾选动作，标签中的 `check` 仍然是产品用语。

- **`enable`、`disable`、`turn on`、`turn off`。** 描述功能开关时，沿用界面名称和文档已选定的动词。若控件因为前置条件未满足而不可操作，可以写它当前不可用。若要写功能让用户具备某项能力，可以用 `lets you`，并明确用户可以做什么。

- 推荐　The API lets you detect features in images.
- 不推荐　The API enables you to detect features in images.
- 不推荐　The API allows you to detect features in images.

这组例句只介绍 API 提供的能力，用常用词 `lets` 就能说清。若要说明调用者有没有权限访问资源，仅说 API 支持这项操作还不够，还要写清允许访问的角色、条件和操作。

- **`enter`、`type`、`press Enter`。** 要提交的是某个值时，可用 `enter`。操作明确要求键入文本时，用 `type`。要按键时写 `press Enter`，让读者能区分输入内容和触发提交。

> In the **Owner** box, enter your name.

> In the **Size** box, type a font size.

- **`copy and paste`、`enter`。** 一步操作只要求字段包含某个值时，写清字段和取值位置。剪贴板或粘贴行为本身会影响操作时，再写明怎样复制和粘贴。

> In the **Query** field, enter the output from the previous step.

这句话明确指出值来自哪一步，读者可以按自己使用的输入方式填入。

- **`directory`、`folder`。** 界面或工具已有固定叫法时沿用它。命令行文档通常用 `directory`，图形界面通常用 `folder`。`dialog` 表示界面对话框，`dialogue` 用于人与人的对话。
- **`run`、`execute`、`call`。** 运行命令、脚本或查询时，`run` 通常足够明确。调用函数或 API 方法时，可以用 `call`。文档需要区分预览、编译、提交和实际执行时，选用能对应具体阶段的动词。
- **`stop`、`cancel`、`exit`、`terminate`。** 根据实际动作说明要停止服务、取消请求、退出程序，还是终止进程。引用 `kill` 命令、信号或系统原有的错误状态时，保留技术名称。需要确切描述中断或退出会不会执行清理工作时，交代相应行为。
- **`please`、`carefully`。** 常规操作可以直接用祈使句。请求读者许可、给读者造成不便，或在处理产品问题时，再根据语境使用 `please`。有必要提醒读者谨慎时，写明需要核对的内容和做错的后果。

- 推荐　Enter the API key that appears in the console.
- 不推荐　Make sure to enter the API key carefully.

第一种明确了密钥从哪里取。若有多把密钥，还需要写明应使用哪一把。

- **`above`、`below`、`under`、`click here`。** 用标题、控件名称、命令或输出名称来指向目标。链接文本直接写读者能查到的内容，以便在链接脱离上下文或页面重排后仍能理解。确实要说前后出现的内容时，可用 `earlier`、`preceding`、`later` 或 `following` 并写出对象名称。`below zero` 等表达数值或层级关系的用法可以保留。
- **`&`、`and`。** 标题、正文和导航文本通常写 `and`。引用本身含 `&` 的控件标签时沿用标签，代码里保留有语法含义的 `&`。空间有限的表头或图示标签可按项目惯例缩写。

#### 状态、版本和度量

- **`deprecated`、`removed`、`unsupported`。** `deprecated` 表示已建议停止使用，功能可能仍可用。`removed` 表示已经移除，`unsupported` 表示超出支持范围。需要读者迁移时，分别说明当前可用性、替代项和已确认的变更版本。

- 推荐　This version of the SDK is deprecated.
- 不推荐　This version of the SDK is deprecated and eventually will be no longer supported.

如果只确认了弃用，就报告这一状态。停止支持的版本、日期或条件已确定时，可进一步写出具体安排。

- **`currently`、`as of this writing`、`presently`。** 只描述产品当前支持的行为时，直接使用现在时。时间点是状态的一部分时，用具体版本、日期或支持区间表达。

- 推荐　Windows isn't supported.
- 不推荐　Windows isn't currently supported.

第一句说明支持范围。第二句多了一个容易让读者以为以后会支持的暗示。确实存在已发布的变更计划时，用有依据的时间点交代计划。

- **`new`、`old`、`latest`、`later`。** 有关产品兼容性或操作步骤的说明，用版本号或发布日期作为参照。写 `version 3.2 or later` 时，读者可以直接判断版本要求。更新指令要求使用发布渠道中的最新版本时，可以用 `latest`。
- **`now`、`soon`、`eventually`、`does not yet`。** `now` 适合交代某一步完成后才成立的状态，或明确比较过去和现在。长期维护的文档直接写当前行为，已经确认的变化用版本、日期或条件界定。介绍尚未实现的能力时，写清它的当前状态以及读者此时可用的路径。
- **`legacy`、`native`。** 写清实际指的是旧协议、进入维护期的接口、平台提供的实现，还是无需额外适配层的支持。需要沿用已约定的项目术语时，在首次出现处说明范围。
- **`grandfathered`、`exempt`。** 旧资源可以继续适用旧规则时，写明哪个对象获得豁免，以及日期、版本或其他适用条件。

- 推荐　The app is exempt because it was released before the new requirements were announced.
- 不推荐　The app is grandfathered in because it was released before the new requirements were announced.

- **`quick`、`easy`、`simply`、`properly`、`performant`。** 分别写操作用时、所需权限或输入、预期结果，以及可以核对的性能指标。描述做法时，写出读者要核对的值、操作顺序和成功条件。描述模型时，按实际评价的是准确率、吞吐量还是延迟来选词和数据。
- **`scale`、`scale up`、`scale down`、`scale out`、`scale in`。** 写清容量是增是减、改变的是单实例资源还是实例数。谈负载规模时，说明多少请求、数据或节点，以及比较的是哪项结果。

- 推荐　The system scales up quickly, but it scales down more slowly.
- 不推荐　The system scales quickly.

第一句把扩容和缩容区分开来。若速度决定容量规划，还要补上测量条件或耗时。

- **`per`、`for each`。** 比率适合用 `per`，例如 `requests per day`。操作需要对每个对象执行一次时，用 `for each`。单位标记有固定符号或界面空间很小时，可以沿用斜线。
- **`limit`、`quota`。** 写清受限制的资源、限制的作用域，以及上限按哪段时间或哪类操作计算。产品区分固定上限和可申请调整的额度时，沿用产品术语，并说明读者能否以及如何调整。
- **`GBps`、`Gbps`、`MBps`、`Mbps`。** 用文字说明速率单位时，明确是字节还是比特。`B` 表示字节，`b` 表示比特。沿用项目对十进制和二进制前缀的规定，涉及换算或配额时写明单位。

#### 技术概念和英文拼写

在文件名、命令名或其他代码元素旁加上表示类别的名词，尤其是在读者无法仅凭名称判断类别时。例如，写 `example.yaml` file，让读者知道这是文件。技术术语的大小写沿用项目拼法。规则复数用 `s` 或 `es`。需要表达多个产品实例或产品归属时，用 `instances of` 等结构保留商标的原有拼写。使用不常见的缩约形式前，检查展开后是否更容易读懂。

- **`authentication`、`authorization`。** 前者确认用户、服务或客户端所声明的身份，后者判断该身份能否执行指定操作。描述处理流程时，分别写明系统验证了谁的身份、授予了哪些权限，或拒绝了哪项请求。
- **`on-premises`。** 指客户在自身设施中管理的资源。在名词前和动词后都保留连字符。

- `An on-premises database.`
- `The database runs on-premises.`

- **`service level agreement`、`service level indicator`、`service level objective`。** 分别表示服务承诺、用于测量的指标和目标。`SLA`、`SLI`、`SLO` 在读者熟悉或已经展开时使用。泛称用小写，引用合同或文档的正式标题时保留其大小写。
- **`content type`、`media type`、`MIME type`。** 写具体 HTTP 字段时，用 `Content-Type`。描述表示数据格式的类型时，用 `media type`，例如 `application/json`。引用 API、界面字段或标准中的实际叫法时沿用原名。
- **`source`、`destination`、`target`。** 描述数据流向时写出从哪里来、送到哪里。描述进程要作用于哪个对象时，用 `target` 并注明对象类型。读者需要按地址或方向配置时，从实际执行者的视角标明进出方向。
- **`ingress`、`egress`。** 泛指入站或出站流量时用小写，并明确方向是相对于哪个网络边界。引用正式资源类型或代码标识符时保留原有大小写，例如 Kubernetes 资源 `Ingress`。
- **`API key`、`access token`、`client secret`、`key pair`、`key-value pair`。** 让名称对应实际发给读者的凭据或数据类型。一对加密密钥用 `key pair`，例如公钥和私钥。一条配置由键及其值组成时，用 `key-value pair`。
- **`runtime`、`run time`。** 指程序运行所用的环境时写 `runtime`。交代程序执行时发生的行为，与 `compile time` 对照时，写 `run time`。描述性能时，直接指明耗时、测量区间及单位。
- **`SSH`、`ssh`、`curl`。** `SSH` 是协议名，`ssh` 是命令名。提到实际要运行的命令时，用代码格式并保留命令的大小写，例如 `curl`。

> To establish an SSH connection, use the `ssh` command.

这句话先说明建立哪种连接，再给出可执行命令。

**组件角色。** 根据实际职责使用 `primary`／`replica`、`leader`／`follower`、`controller`／`worker` 或 `active`／`standby`。例如，`replica` 告诉读者该实例保存一份副本，`standby` 则交代当前由其他实例处理工作。已有命令或配置项包含旧名称时，按代码字面形式标出名称，并说明它对应的实际角色。

| 名词或形容词                                         | 动词                  | 用法                                               |
| ---------------------------------------------------- | --------------------- | -------------------------------------------------- |
| `failover`                                           | `fail over`           | 故障转移机制与执行故障转移的动作。                 |
| `login`                                              | `log in`              | 登录信息或登录界面与执行登录的动作。               |
| `sign-in`、`sign-out`                                | `sign in`、`sign out` | 登录或退出流程与执行相应动作。                     |
| `setup`                                              | `set up`              | 设置过程或结果与执行设置的动作。                   |
| `startup`                                            | `start up`            | 启动过程以及启动时发生的事情与启动动作。           |
| `timeout`                                            | `time out`            | 超时配置或状态与操作达到时限而停止的动作。         |
| `plugin`（名词）、`plug-in`（形容词）                | `plug in`             | 插件、插件有关的特征和接入的动作。                 |
| `load balancing`（名词）、`load-balancing`（形容词） | `balance load`        | 负载均衡这一机制、相关属性与分配负载的动作。       |

名词短语用于修饰另一个名词时，有些形式会用连字符。例如，`third party` 和 `third-party service`，以及 `time zone` 和 `time-zone setting`。持续使用同一拼写可以让读者通过搜索定位概念。项目没有既定拼写时，可采用 `backend`、`frontend`、`codebase`、`data type`、`filename`、`file system`、`hostname`、`namespace`、`plain text`、`read-only`、`runbook`、`subcommand`、`timestamp`、`web server` 和 `whitespace`。

## 开发者文档

沿用项目中同一文体的组织方式和术语。缺少先例时，参考 [Diátaxis 文档分类](https://diataxis.fr/start-here/)和 [Google 开发者文档风格指南](https://developers.google.com/style#reference-hierarchy)。

标题和标签用句式大小写。首词按句首规则大写，其他词按普通句子的规则处理。商标、产品名称和已有的界面标签沿用正式拼写。短标题和界面标签需要表达状态或动作时，补上能消除歧义的动词。例如，`Access is denied` 用 `is` 明确表达访问被拒绝的状态。省略它的写法是 `Access denied`。

### 参考文档

按查阅对象组织条目。摘要给出含义或行为，正文补充使用所需的细节。读者需要转到其他条目时，链接文字应说明能查到什么。[Google 交叉引用指南](https://developers.google.com/style/cross-references)

### 操作指南

从读者实际开始的位置写起，按执行顺序说明操作。需要确认成功或决定下一步时，紧接动作写出可观察的结果。界面操作沿用控件名称，仅在操作依赖特定设备时指定输入方式。[Google 操作步骤指南](https://developers.google.com/style/procedures)、[Microsoft 界面操作指南](https://learn.microsoft.com/en-us/style-guide/procedures-instructions/describing-interactions-with-ui)

描述产品当前行为时，用现在时和陈述语气。让读者执行操作时，用祈使句说清能做什么。限制或禁止会影响操作时，明确写出要求。用标题、控件名称或输出名称指向目标。窗口和版式变化后，读者仍能按名称定位。

#### 先写条件、用途或目标

读者需要先判断一条指令是否适用时，把条件、用途或目标放在动作前。这样，读者读到句首就能决定要不要继续，尤其适用于会删除内容的操作、可选的延伸阅读，以及只在某些环境出现的后果。

- 推荐　For more information, see [link to other document].
- 不推荐　See [link to other document] for more information.

- 推荐　To delete the entire document, click **Delete**.
- 不推荐　Click **Delete** if you want to delete the entire document.

- 推荐　If your app is located in one of the following regions, using custom domains might add noticeable latency to responses:
- 不推荐　Using custom domains might add noticeable latency to responses if your app is located in one of the following regions:

第一组先告诉读者链接提供什么。第二组先说清点击会删除整份文档。第三组让读者先按部署地区判断延迟说明是否适用。

#### 为常见任务给出一条可执行路径

针对明确的目标，先给出主要读者能走通的做法。标题围绕读者要完成的任务，示例和步骤采用读者最可能遇到的场景。需要跨产品或工具协作时，说明从哪个产品开始、何时切换，以及在下一步使用什么结果。替代路径确实适用于不同环境或约束时，写出选择它的条件。

可复制的命令给出完成常见场景需要的参数。读者须自行替换的值，紧挨命令说明。其他参数按使用条件另作说明，让读者能先执行完整的一条命令，再按需调整。

#### 写清要求、建议和实际结果

写操作或结果之前，先确定句子要表达的是必须做的事、推荐的做法、可以选择的动作、预期会发生的结果，还是只在部分情况下会发生的结果。

- 操作必需时，用 `must` 或直接用祈使句。例如，`Do the following before you continue.`
- 推荐一种做法时，按[开发者文档中的人称](#开发者文档中的人称)用 `We recommend ...` 或写明提出建议的组织。对公认的实践，可以用 `should`，例如 `You should use a strong password ...` 或 `You should follow the principle of least privilege ....`。读者依靠这个词来判断能否跳过某一步时，明确写出这是前提、建议还是可选动作。
- 操作可选时，写清读者可以选择的做法。例如，`You can also use approach B to solve the same problem.`
- 结果在该条件下是预期行为时，直接描述结果。例如，`The process returns 10 items.`
- 结果只在部分情况下出现时，写明触发条件或说明这种可能性。例如，`The process can take about 30 minutes.`

`The value should be true.` 让读者难以判断值由谁设置，以及什么时候要改。按实际行为选用对应的写法。

- `You must set the value to true.` 读者必须设置。
- `The server sets the value to true.` 服务器会设置。
- `If the value is false, follow these steps to change it to true.` 只有值为假时，读者才需要执行这些操作。

下面三组分别把含糊的 `should` 改成明确的要求、实际行为和操作步骤。

- 推荐　Ensure that the Classroom Share Button conforms to our min-max size guidelines and related color/button templates.
- 不推荐　The Classroom Share Button should conform to our min-max size guidelines and related color and button templates.

尺寸、颜色和模板是实现按钮时要遵守的要求。`Ensure` 明确要求实现者检查是否符合规范。

- 推荐　The column of the data table that the filter operates on.
- 不推荐　The column of the data table that the filter should operate on.

这里描述过滤器实际作用于哪一列。`operates on` 让读者知道配置所指的对象，`should operate on` 容易被读成期望达到的状态。

- 推荐　Whether it's a brand new project or an existing one, perform the following steps.
- 不推荐　Whether it's a brand new project or an existing one, here's what you should do.

这组步骤同时适用于新项目和已有项目。`perform` 交代两类读者都需要执行后面的步骤。

### 教程

围绕一项初学者能亲手完成的练习展开。给出起点，让读者做到最后能看到练习的结果。

### 原理说明

从读者看到的现象讲起，说明什么条件触发了什么变化，以及变化怎样导致结果。原因尚未证实时，区分已观察到的事实和推测的原因。

## 比较

比较时对齐目标和条件，把差异与它造成的结果放在一起。需要读者在多个方案中作选择时，指出哪项差异决定取舍。

介绍改动前，核对所比较的两个版本。在同一场景下，先写原先的结果，再写改后的结果。两版都有的行为只在理解差异时作为背景。多项改动共同实现一个结果时，直接写这个结果。若改变的是执行顺序、职责归属或失败后的状态，就写清这层差别。

## 结果报告

对照用户的实际目标，说明交付了什么、观察到什么结果、目标达成到什么程度。只测到间接指标时，说明指标与目标的关系，以及指标的变化还不能证明哪些实际效果。

引用检查结果时，写清检查覆盖的改动。若覆盖范围不足，或检查失败、超时、未执行，导致无法判断目标是否达成，说明哪些结果尚未确认，以及这对使用成果有什么影响。

## Changelog

撰写发布说明时，参阅 [Changelog](references/changelog.md)。

## 代码注释

按读者查阅注释时能看到的代码，判断还需要说明什么。调用者查阅接口时通常能看到声明和文档，维护者则能对照实现阅读。读者眼前的代码已经清楚表达的内容，无须另作解释。

沿用项目中同类声明或实现的注释风格。撰写或改写文档注释时，即使项目已有先例，也要主动查找并比较多个优质范例。可以从本项目、语言标准库、成熟的同领域项目或权威文档中，选取接口职责、调用场景和行为保证相近的例子。同类接口可复用已有参考。借鉴范例如何组织和表达信息，实际行为以本项目的契约和源码为准。范例提到的细节，仍按当前读者的需要取舍。

### 文档注释的摘要与正文

摘要可能单独出现在搜索结果或接口列表中。让读者只看摘要就能知道接口做什么。为了把这句话说完整，可以用到名称或签名中已有的信息。参见 [rustdoc 文档写作指南](https://doc.rust-lang.org/rustdoc/how-to-write-documentation.html)和 [PEP 257 的多行文档字符串约定](https://peps.python.org/pep-0257/#multi-line-docstrings)。

结合声明、实现和实际调用，先弄清调用者为什么使用这个接口，接口对什么对象做了什么，调用者能观察到什么结果。用主句直接表达核心行为。主句说错了动作、对象或结果时，先重写主句，再斟酌用词。

正文承接摘要，补充调用者正确使用接口、解释结果所需的信息。摘要已经足够时，到此为止。

从领域内对该概念的通常理解出发，说明当前接口特有的语义。涉及多个对象时，写清各自在操作中的角色。内部不变量会影响调用者判断时，写出由此产生的保证或限制。组合使用时也只说明当前接口承担的职责，其他接口的细节和完整用法放在相应文档中，必要时提供链接。

### 区分接口的行为和调用方的用途

调用点能帮助你看出一项保证为什么重要。写摘要时，想一想换一个调用方后，哪些描述仍然成立。避免把某个调用方处理的数据、选择的参数或要完成的任务写成接口本身的限制。

例如，一个函数按给定的比较规则合并两个有序序列。日志查看器用它把两台服务器的日志按时间合并。

- 推荐　Merges two sorted sequences in the order defined by `compare`.
- 不推荐　Merges log entries from two servers in chronological order.

第二句准确描述了日志查看器的用途。读者单看这句，却可能以为函数会读取日志中的时间戳。第一句说明顺序由谁决定。即使两个调用方处理的都是日志，一个按时间排列，另一个按严重程度排列，这句说明也适用。

如果日志查看器还提供了一个固定按时间合并日志的方法，时间顺序就是这个方法对调用者的保证，应该写进它的摘要。

### 类型、字段与常量

类型摘要说明一个实例代表什么，或它为调用者提供什么能力。若初始状态决定了实例能否直接使用，在类型文档中写明这个状态。[Go 文档注释中的类型说明](https://go.dev/doc/comment#types)

字段和常量说明值在所属对象中的含义。数值可能需要单位，集合可能需要说明元素顺序或对应关系。

### 函数与方法

首句写调用者得到的结果或可观察的状态变化。参数或返回值的类型不足以确定用法时，补上缺少的语义。例如，同样是接收一个集合，替换原有内容和追加元素会产生不同的结果。[Go 文档注释中的函数说明](https://go.dev/doc/comment#funcs)、[Google C++ 函数注释指南](https://google.github.io/styleguide/cppguide.html#Function_Comments)

只把本接口交给调用者的责任写成调用前提。例如，方法在返回后仍保留传入的引用，调用者就需要知道对象要活多久。设置密码本身无须解释认证协议。

沿实际调用链检查各层如何处理或转换错误，确认本接口产生的错误和下层返回的错误中，哪些最终会传给调用者。用调用者熟悉的领域概念说明触发条件。错误类型或分类会影响调用者的处理方式时，再说明对应关系。

失败后的状态或副作用会影响下一步操作时，写清调用者从这个错误能确定什么，哪些结果仍无法确定。

#### 何时陈述条件，何时给出步骤

读者查阅接口时，通常要判断手头的数据能否直接使用。用陈述句写清输入必须满足的条件。读者跟着示例完成任务时，用祈使句说明下一步要做什么。即使两句话都写在同一段文档注释里，也要区分函数的行为和读者的动作。参见 [Google 开发者文档中的人称与语气](https://developers.google.com/style/person)和 [Google C++ 函数注释指南](https://google.github.io/styleguide/cppguide.html#Function_Comments)。

同一个排序要求，在接口说明和使用示例中有不同的写法。

- 接口说明　Both input sequences must be sorted according to `compare`.
- 使用示例　Sort both log files by timestamp, then merge them.

第一句告诉读者怎样判断输入是否合格。两个序列即使各自有序，采用的比较规则也必须和合并时一致。第二句适用于示例从两份乱序日志开始的情形。把它写成通用前提，会让已经拿到有序数据的读者以为还要再排一次。

有时调用者必须执行某个动作。比如，函数返回的流需要由调用者关闭。只写 `The stream must be closed.` 会留下一个问题，究竟谁负责关闭它？写成 `Close the returned stream when you finish reading.` 就能同时交代责任和时机。

### 实现注释

撰写或审查实现注释时，按以下顺序判断。

1. 结合声明、实现和调用点，判断去掉注释后，维护者会遗漏什么信息，或做出什么错误判断。
   如果没有具体的信息缺失，省去这条注释。
2. 如果理解困难源于命名或代码结构，先判断能否通过改善代码本身消除歧义。
   修改代码超出授权范围时，单独提出建议。
3. 对仍需解释的设计选择、约束和不变量，说明它们如何影响当前实现，以及维护者修改代码时需要注意什么。
4. 确定需要保留的信息后，再检查措辞、语法和上下文的连贯性。

遵守项目对安全说明及其他必要注释的要求。

## 指令写作

编写、修改或审查 Agent 指令时，按[指令写作](references/rules-and-prompts.md)确定要求并检验指令。
