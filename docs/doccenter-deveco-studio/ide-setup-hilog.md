[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-setup-hilog)

[]()[]()  
# 日志分析
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/q2Y0q9gYS1uDs14dZ5cVvQ/note_3.0-zh-cn.png) 

打印日志请查看[使用HiLog打印日志](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hilog-guidelines-arkts)。
 

 
DevEco Studio提供了“Log > HiLog”窗口查看设备当前所有应用实时打印的日志信息。HiLog默认显示的日志为以下6个部分。
  


 | 
第一列
   | 
第二列
   | 
第三列
   | 
第四列
   | 
第五列
   | 
第六列
  
  
 | 
时间戳
   | 
进程ID和线程ID
   | 
日志标签
   | 
应用包名
   | 
日志级别
   | 
日志内容
  
  
 
 
开发者可通过设置包名、日志级别和搜索关键词来筛选日志信息，还可以使用自定义日志显示格式、日志导出、显示最新日志等功能。
 
HiLog窗口左侧各个按钮的作用为：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/KUVUrO5aRdmoZOKKW6r7LA/zh-cn_image_0000002793023874.png)：单击该按钮可以向上翻页，日志窗口取消自动滚动。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/ofH_eS40QByq_SJop6Q5ng/zh-cn_image_0000002821743815.png)：单击该按钮可以向下翻页，日志窗口取消自动滚动。如果翻页已到底部，日志窗口自动滚动。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/3V1i-C-kSUy_4x5kJJbGgw/zh-cn_image_0000002821743805.png)：当该按钮处于选中状态时，日志自动换行显示，否则日志按行显示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/uwkwpboIRieB0LF4acFNAA/zh-cn_image_0000002792863904.png)：当该按钮处于选中状态时，日志自动滚动到窗口底部，否则停留在当前日志显示处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/-VqS-_3jTEW4k9Gogza2KA/zh-cn_image_0000002821823805.png)：单击该按钮可以重新开启日志接收，会重新加载设备缓存日志。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/jWvqp3h8RfWbEtxzAb1F3w/zh-cn_image_0000002792863894.png)：单击该按钮可以清空窗口日志和设备缓存。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/Vb_UekNcT8WnBEBoK1YFIg/zh-cn_image_0000002792863910.png)：单击该按钮可以对当前选择的设备屏幕进行截屏，并保存在本地。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/82QFgWdLQGWOhRA-kaaECA/zh-cn_image_0000002821823807.png)：单击该按钮可以对当前选择的设备进行录屏，并保存在本地。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/Od0IOfDgT5mD47V9voSJIQ/zh-cn_image_0000002792863896.png)：单击该按钮可以保存日志缓存到指定文件（在线日志）或保存离线日志文件（离线日志）。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/OQG3RTmqRFaAxHOvCJBHUg/zh-cn_image_0000002793023872.png)：单击该按钮可以自动选择和切换已连接的设备。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/Ce2F34XtRIWhX1ULfclERQ/zh-cn_image_0000002821823795.png)：单击该按钮可以切换日志视图以及自定义日志格式。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/avrWDFk-TfiTAsztPZVeyA/zh-cn_image_0000002792863898.png)：单击该按钮可以关闭当前日志窗口。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/u2ZTrwDxReKT2zfI614rMw/zh-cn_image_0000002793023830.png)：单击该按钮可以跳转到HiLog日志相关的在线帮助文档。
 
[]()[]()
#### 过滤日志

 
[]()[]()
#### [h2]按关键字过滤日志

在HiLog搜索框中输入希望过滤的信息，即可过滤显示所有包含此信息的日志。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/npFQGtuyTx6se5dVc_X2Iw/zh-cn_image_0000002821823815.png)按钮表示是否区分大小写，![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/PO7_8TTzTcON3QRArcF9jg/zh-cn_image_0000002821823831.png)按钮表示是否按照正则表达式匹配过滤，![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/Pp8VU1iPRGeeRbV5Kqu0-A/zh-cn_image_0000002793023834.png)按钮表示关键字是否高亮。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/ou2C-OklRemD12r6ANCuIQ/zh-cn_image_0000002792863872.png)
 
从DevEco Studio 6.0.2 Beta1版本开始，支持使用逻辑运算符&拼接多个关键字，精准搜索日志，&字符前后要有空格。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/8p5Rm_pMTSG5A4ExvIC2nA/zh-cn_image_0000002792863912.png)
 
 
[]()[]()
#### [h2]使用默认提供的过滤配置

HiLog提供多种默认的过滤模式，开发者不需要反复输入关键字过滤日志信息，只需要切换相应的过滤项，即可快速过滤所需的日志。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/9wxKyFIjQ2KOG0RTtz92Iw/zh-cn_image_0000002792863870.png)
 

- All logs of selected app：按照应用进程过滤日志。

- User logs of selected app：按照应用进程过滤用户输出的日志。

 
当选择All logs of selected app或User logs of selected app时，进程过滤下拉框处于可选状态，可选择相应的选项过滤想查看的进程日志。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/kNe_uwyHQjKDBBmyr7E75A/note_3.0-zh-cn.png) 

由于设备启动时，USB调试开关没有开启，部分系统应用没注册上，HiLog进程列表无法显示未注册上的系统应用，如需查看此部分的日志，可以[按关键字过滤](#section1264082914019)查看，或者保持USB调试开关打开的状态，重启设备。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/z60nOPcZSvm28qICtcH66A/zh-cn_image_0000002792863908.png)
 
进程选择窗口可输入PID或应用名的关键字搜索要过滤的进程。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/Rj2b2U1sRb6bJY-ib44zAA/zh-cn_image_0000002793023846.png)
 
 
[]()[]()
#### [h2]按日志级别过滤日志

HiLog提供日志级别过滤，用来过滤某一级别及以上的日志。日志级别分为Debug、Info、Warn、Error、Fatal五个级别。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/bL89-n6LQQSsElNUcfiMqw/zh-cn_image_0000002821823803.png)
 
如选择Warn级别，则过滤展示Warn级别与Warn级别以上的日志信息，即展示Warn、Error、Fatal三个级别。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/IaYfb_6wS3Ss6WuhP3nJ0g/zh-cn_image_0000002821743821.png)
 
 
[]()[]()
#### [h2]按日志标签过滤日志

从26.0.0版本开始，支持根据日志标签过滤日志，可输入多个标签，不同标签之间使用英文逗号分隔。如包含特殊字符，标签需要添加引号。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/1f3Z3ogERY25moA5Rm9usQ/zh-cn_image_0000002821823783.png)
 
 
[]()[]()
#### [h2]按自定义过滤项过滤日志

除默认过滤项外，HiLog还提供配置自定义过滤项的途径以供开发者按照实际需求过滤日志，并保存此过滤配置以供重复使用。
 
点击Config custom filter时将弹出自定义过滤配置窗口。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/w95mFhD7Soen18Tf6PGs-w/zh-cn_image_0000002821743813.png)
 
先前介绍的过滤选项此处均可配置，同时增加了Package name和Set to all projects配置项。
 

- Set to all projects：此配置当前工程及其他所有工程均可用。

- Package name：按应用包名过滤日志。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/1cNZJg1AR1CQBh-uE2b9yQ/zh-cn_image_0000002821743787.png)
 
当配置完后将自动切换至此过滤配置。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/oJwdtbpnQDifXTizc2eYhQ/zh-cn_image_0000002821743795.png)
 
切换至此自定义配置时，日志级别过滤窗口和关键字过滤窗口将在此自定义配置过滤出的日志的基础上再进行过滤。
 

 
 
[]()[]()
#### 自定义日志显示格式

开发者可以通过配置自定义格式，限制每条日志只显示用户关注的信息。
 
点击左侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/076PpJFiTzecOAlN_nyvTQ/zh-cn_image_0000002792863892.png)图标，将弹出自定义格式窗口。
 

- Standard Views：默认显示所有信息。

- Compact Views：默认显示日志级别与日志信息。

- Modify Views：进入“Hilog Format”窗口后，可以按照需要自定义日志格式。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/zaBOoAKJQTq7pIE70bAI3g/zh-cn_image_0000002793023856.png)
 
在“Hilog Format”中自定义日志格式：
 

- Use as default view for new windows：新建的HiLog窗口以Standard模式显示还是以Compact模式显示，新建后开发者可再自行切换其显示模式。

- Show timestamp：是否显示日期时间 。
Format：Datetime/Time 显示日期时间/只显示时间。
 

- Show process id：是否显示PID-TID 。
Include thread id：是否显示TID。
 

- Show domain/processname/tags：可以勾选以下三个选项决定是否显示domain、processname、tag。
Show domains：是否显示domain。
 
Show processnames：是否显示processname。
 
Show tags：是否显示tag。
 
Total column width：domain/processname/tags列的最大宽度，超长信息将会缩略显示并以ToolTip形式显示以上勾选内容的完整信息。
 

- Show package names：是否显示应用包名。
Package column width：包名列的最大宽度，超长信息将会缩略显示并以ToolTip形式显示完整信息。
 

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/L7roPJfVSYCpnpFBBvM96A/zh-cn_image_0000002792863902.png)
 
 
[]()[]()
#### 超长日志自动换行

当日志的消息过长时，日志窗口可能不能完整显示日志消息，需要拖动滚动条查看信息。此时开发者可以点击Soft-Wrap按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/IzYCtDMuRQuL7rlcYHWQog/zh-cn_image_0000002821823781.png)控制日志消息自动换行。
 
图1 未开启自动换行
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/CoMbmT8DQyGwLXHSdXJn3g/zh-cn_image_0000002792863920.png)
 
图2 开启自动换行
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/gBUKmc5pTtyhTYmp-JLIJQ/zh-cn_image_0000002821823787.png)
 
 
[]()[]()
#### 显示最新日志

设备输出的日志信息会实时刷新到HiLog窗口底部，用户可点击Scroll to End按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/nGVmsCOuQKe48PGH6G-_QQ/zh-cn_image_0000002821823809.png)使HiLog一直显示底部的最新日志信息。当观察到需要的日志时，点击HiLog窗口，即可停止滚动，停留在当前行，以便查看日志信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/0Lc5jQ9FSA6BIkBGA9jaPA/zh-cn_image_0000002792863888.gif)
 
 
[]()[]()
#### 导出日志信息

用户可将经上述步骤过滤后的关键日志信息保存到本地，以便进一步分析。
 
点击Export HiLog按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/WSj5OgDYSsWsOr1Rcgnehg/zh-cn_image_0000002793023838.png)，在弹出的Export HiLog To窗口中选择保存路径。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/a-kExc0TSh6MdehxWoXPaw/zh-cn_image_0000002821743785.png)
 
 
[]()[]()
#### 清除日志缓存

与日志相关的缓存有两个：设备端日志缓存、HiLog窗口缓存。
 
HiLog显示日志信息的流程为：
 

- 应用输出日志信息至设备端日志缓存；

- Log组件将设备端日志缓存取出，保存在HiLog窗口缓存中；

- HiLog窗口根据过滤条件，将HiLog窗口缓存中的消息显示在界面中。

 
点击Clear All按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/CLuPNCRHSkaWDAbZcOEWbQ/zh-cn_image_0000002821743781.png)，将同时清除设备日志缓存和HiLog窗口日志缓存，以及当前已经打印的日志。HiLog窗口将显示执行清除操作后，新输出至设备端缓存的日志信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/HPTjZxAmRb-Po3GIRzxJxA/zh-cn_image_0000002793023842.png)
 
 
[]()[]()
#### 设置HiLog窗口缓存

HiLog窗口显示的日志信息保存在此窗口的缓存中，缓存的大小决定了当前窗口能显示的日志信息的最大数量，当日志超出缓存上限时，窗口中最早的日志将会被清除，新日志在窗口底部输出。开发者可以自行设置窗口的缓存大小。
 
点击Settings > Buffer，进入缓存设置窗口。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/JtGeMf2WRxybhrIoEnJmSw/zh-cn_image_0000002793023868.png)
 
默认缓存大小为4096K，变更缓存大小需重启HiLog窗口后生效。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/yXAouWwAQc6KhHkfyKB22g/zh-cn_image_0000002793023852.png)
 
重启HiLog窗口操作：先点击下方的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/7b8EvZ2XTb-E42Txl86tAg/zh-cn_image_0000002821743797.png)按钮，再点击上方的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/2DcyJZ_xSdqR2NTD0h0cBg/zh-cn_image_0000002793023832.png)按钮中的Online Log即可。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/Qyrac-QmTjuIvA8vVTgBbA/zh-cn_image_0000002821743773.png)
 

 
当日志量超出缓存时，顶部的旧日志不断被清除，因而顶部日志信息处于不停滚动的状态。此时若想查看此处的日志信息，可在日志滚动时，点击右键，勾选Pause Output暂停窗口打印，查看完后再取消勾选，重新开始打印日志。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/cnyCiskzSKym9wBppESoBg/zh-cn_image_0000002792863914.png)
 
 
[]()[]()
#### 设置设备端日志缓存

使用hdc shell hilog -g命令可查看当前设备端设置的日志缓存，默认为256K。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/sf9zKuAPQCmHoQphf64IWg/zh-cn_image_0000002821743811.png)
 
使用hdc shell hilog -G命令可更改设备端日志缓存大小。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/l1WSdA0URSyDzEe52Flptg/zh-cn_image_0000002793023878.png)
 
配合-t参数可单独设置某一类型的日志缓存大小。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/sfx1ctTyRhqnBG7i6MynYw/zh-cn_image_0000002821743799.png)
 
超出设备端缓存日志将被落盘于设备data/log/hilog路径下，开发者可在此目录下载历史hilog日志并查看。
 
 
[]()[]()
#### 查看/导出设备离线日志

DevEco Studio提供查看设备离线日志的功能，支持查看设备中/data/log/hilog路径中的日志，离线日志窗口中展示的是经过解析和DevEco Studio格式化之后的日志。
 
点击HiLog窗口左上角New，随后点击Offline Log即可打开离线日志窗口。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/M6asiyxzTKe3qZ_r03oKVA/zh-cn_image_0000002793023862.png)
 
离线日志窗口左边工具栏中的按钮、日志级别下拉框和搜索框和在线日志的功能一致，设备下拉框仅支持选择真机和模拟器。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/jxbbn4YXS-KrZq6MXgRqzQ/zh-cn_image_0000002821743801.png)
 
离线日志支持通过时间筛选设备上的日志文件，默认时间范围为打开窗口时的前三十分钟，除显示格式外，也支持通过键入yyyyMMddHHmm后回车进行时间输入。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/SkVfjby_SVCx5j5RsA48lA/zh-cn_image_0000002821823785.png)
 
在输入时间之后，日志文件下拉框会进行刷新，点击文件会从设备端下载并自动解析后输出到离线日志窗口。
 
由于最新的日志文件内容还在更新中，在达到设定的大小前，内容会不断增多。如果重新打开离线日志窗口或者修改时间，日志文件列表都会刷新，会从设备端重新下载最新的日志文件，解析的内容会更多。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/ipYcmLRpRxS1P7XSLT4lTQ/zh-cn_image_0000002821743793.png)离线日志窗口能输出的文本量可参考[设置HiLog窗口缓存](#section106741332995)进行设置，设置较小可能无法显示选择文件的所有日志，推荐设置6M(6144K)。
 
通过设置窗口的缓存大小可能无法展示完整的日志，可点击左侧工具栏的保存按钮导出离线日志，支持导出解析后未经DevEco Studio格式化的原始日志文件，导出的文件可以看到完整日志。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/GpNpE55BT8-7m32d9rx8Gg/zh-cn_image_0000002793023840.png)
 
 
[]()[]()
#### 终止应用

从DevEco Studio 6.0.0 Beta5版本开始，在日志窗口点击右键 > Force Stop App，可以终止该日志所属进程的应用，不支持系统应用和release签名的应用。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/nskdcMmJTRq1RjN8SnxuxQ/zh-cn_image_0000002821823825.png)
