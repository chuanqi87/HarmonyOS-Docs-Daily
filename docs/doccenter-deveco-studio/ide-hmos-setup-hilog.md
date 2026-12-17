[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-setup-hilog)

[]()[]()  
# 日志分析
 

鸿蒙电脑DevEco Studio提供了“日志 > HiLog”窗口来查看设备当前所有应用实时打印的日志信息。点击DevEco Studio底部![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/v_nGV2wkSLCyb4J43rvPOw/zh-cn_image_0000002820720897.png)图标打开日志面板并点击HiLog，进入HiLog日志面板。
 
HiLog默认显示的日志为以下6个部分：
  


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
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/JCnmdnqORUeAsoT7oUyB0w/zh-cn_image_0000002792000928.png)：当该按钮处于选中状态时，日志自动换行显示，否则日志按行显示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/HqjbNrgdTgawlA-5HZe_cw/zh-cn_image_0000002820720903.png)：当该按钮处于选中状态时，日志自动滚动到窗口底部，否则停留在当前日志显示处。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/zesR8z4oS_SH0ClD4BNsXw/zh-cn_image_0000002820680887.png)：单击该按钮可以清空窗口日志和设备缓存。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/DQPe_51rS4W0ooD6tKcXQw/zh-cn_image_0000002820680889.png)：单击该按钮可以对当前选择的设备屏幕进行截屏，并保存在本地。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/mJK629owQf6eNLR0eJh7Hw/zh-cn_image_0000002792000920.png)：单击该按钮可以保存日志缓存到指定文件。
 
[]()[]()
#### 过滤日志

 
[]()[]()
#### [h2]按关键字过滤日志

在HiLog搜索框中输入需要过滤的信息，即可过滤所有包含此信息的日志。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/WrPMuC3SQoq6mBlpId1oNg/zh-cn_image_0000002820720891.png)按钮表示是否区分大小写，![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/BGfy354NT7mdjcvL2GJ7ig/zh-cn_image_0000002820720895.png)按钮表示是否按照正则表达式匹配过滤。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/v_gutnptRAWcVOmFH2HaBQ/zh-cn_image_0000002791840954.png)
 
 
[]()[]()
#### [h2]使用默认提供的过滤配置

HiLog提供多种默认的过滤模式，无需反复输入关键字过滤日志信息，只需要切换相应的过滤项，即可快速过滤所需的日志。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/bRj8O5ZXSEuuhEM6u6Oxog/zh-cn_image_0000002791840970.png)
 

- 选中应用的所有日志：按照应用进程过滤日志。

- 选中应用的用户日志：按照应用进程过滤用户输出的日志。

 
当使用选中应用的所有日志或选中应用的用户日志时，进程过滤下拉框处于可选状态，可选择相应的选项过滤想查看的进程日志。
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/vkwuReGkSdWlBDdXaGkbvQ/zh-cn_image_0000002792000922.png)
 
[]()[]()
#### [h2]按日志级别过滤日志

HiLog提供日志级别过滤，用来过滤一个或多个级别的日志。日志级别分为Debug、Info、Warn、Error、Fatal五个级别。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/4SAwa-JHStGnbCu2-cFb_Q/zh-cn_image_0000002820720889.png)
 
 
[]()[]()
#### [h2]按自定义过滤项过滤日志

除默认过滤项外，HiLog还提供配置自定义过滤项的途径以供开发者按照实际需求过滤日志，并保存此过滤配置以供重复使用。
 
点击新建自定义过滤配置时将弹出自定义过滤配置窗口。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/jkrigs6ISDmcPocYhCRebA/zh-cn_image_0000002792000924.png)
 
先前介绍的过滤选项此处均可配置，同时增加了应用包名和同步至所有工程配置项。
 

- 同步至所有工程：此配置当前工程及其他所有工程均可用。

- 应用包名：按应用包名过滤日志。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/oqnbL54sSImyCVC3agu-Mw/zh-cn_image_0000002791840942.png)
 

 
当配置完后将自动切换至此过滤配置。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/AJ2X5ph-QZm7T2194CzdTQ/zh-cn_image_0000002792000938.png)
 
切换至此自定义配置时，日志级别过滤窗口和关键字过滤窗口将在此自定义配置过滤出的日志的基础上再进行过滤。
 
 
[]()[]()
#### 修改日志显示格式

支持开发者修改日志显示的格式。点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/uXSQdHabSJWhP3QZJr23EQ/zh-cn_image_0000002792000916.png)图标。
 

- 标准视图：默认显示所有信息。

- 紧凑视图：默认显示日志级别与日志信息。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/UbfVOQ-oRfanOIJ8xaNwpg/zh-cn_image_0000002820720901.png)
 
 
[]()[]()
#### 超长日志自动换行

当单行日志过长时，用户可点击自动换行来使日志信息自适应当前窗口宽度，在末尾自动换行，在当前窗口中完整显示。
 
当日志消息过长时，日志窗口可能不能完整显示，需要拖动滚动条查看信息。此时开发者可以点击按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/EgjN24qnRxu8Yu7vmI5k8w/zh-cn_image_0000002791840956.png)控制日志消息自动换行。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/SjlxbfKvRR-dImZ0Mj0Quw/zh-cn_image_0000002820680879.png)
 
 
[]()[]()
#### 显示最新日志

设备输出的日志信息会实时刷新到HiLog窗口底部，用户可点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/bzPjjJM6QXuyYO7tF5l1ng/zh-cn_image_0000002820680903.png)按钮使HiLog一直显示底部的最新日志信息。当观察到需要的日志时，点击HiLog窗口，即可停止滚动，停留在当前行，以便查看日志信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/Tvm3KdFQTNCr82SECEqF_w/zh-cn_image_0000002820720907.png)
 
 
[]()[]()
#### 导出日志信息

开发者可将经过过滤后的关键日志信息保存到本地，以便进一步分析。
 
点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/5ya-XLC0Su2lEu3mBmxY4A/zh-cn_image_0000002820720885.png)按钮，在弹出的窗口中选择保存路径。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/nALKqRhDRjiAR_oaKOplyw/zh-cn_image_0000002792000940.png)
 
 
[]()[]()
#### 清除日志缓存

与日志相关的缓存有两个：设备端日志缓存、HiLog窗口缓存。
 
HiLog显示日志信息的流程为：
 

- 应用输出日志信息至设备端日志缓存；

- 日志组件将设备端日志缓存取出，保存在HiLog窗口缓存中；

- HiLog窗口根据过滤条件，将HiLog窗口缓存中的消息显示在界面中。

 
点击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/m5AvYKKxRyadW0QQ4c29xQ/zh-cn_image_0000002820720883.png)按钮，将弹出两个选项：清除控制台日志、清除设备日志。
 

- 清除控制台日志：清除HiLog窗口日志缓存。日志组件将重新从设备端日志缓存读取日志消息，因而执行清除操作前已保存在设备端日志缓存的日志消息会显示到HiLog窗口中。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/Q8aTq38gQkWNByVW9bdC6w/zh-cn_image_0000002791840948.png)
 

- 清除设备日志：清除设备端日志缓存。此操作将清除设备端日志缓存和HiLog窗口缓存。HiLog窗口将显示执行清除操作后，新输出至设备端缓存的日志信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/qxY6Z6HNSb2ADBpfgUOKDw/zh-cn_image_0000002820720899.png)
 

 
 
[]()[]()
#### 设置HiLog窗口缓存

HiLog窗口显示的日志信息保存在此窗口的缓存中，缓存的大小决定了当前窗口能显示的日志信息的最大数量，当日志超出缓存上限时，窗口中最早的日志将会被清除，新日志在窗口底部输出。开发者可以自行设置窗口的缓存大小。
 
进入文件 > 设置 > 扩展 > HiLog Console面板，或点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/7yaWUnzURnGn9th3hVEfUg/zh-cn_image_0000002820680905.png)图标，选择控制台设置 > 缓冲区，默认缓存大小为4096KB，变更缓存大小后实时生效。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/9ravEl5sSQGzXctwOVOkDQ/zh-cn_image_0000002820680881.png)
 
 
[]()[]()
#### 设置设备端日志缓存

使用hdc shell hilog -g命令可查看当前设备端设置的日志缓存。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/89dFG9XPSKOXNxHfZ0BEXQ/zh-cn_image_0000002792000934.png)
 
使用hdc shell hilog -G命令可更改设备端日志缓存大小。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/47LTpdunQBCg1WMoCIeRfQ/zh-cn_image_0000002792000930.png)
 
配合-t参数可单独设置某一类型的日志缓存大小。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/-bZylYovSbe-LXLS-viHtg/zh-cn_image_0000002792000936.png)
 
超出设备端缓存日志将被落盘于设备data/log/hilog路径下，开发者可在此目录下载历史hilog日志并查看。
