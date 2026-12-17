[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/performance-troubleshootin-0001)

[]()[]()  
# Web页面点击响应慢
 

[]()[]()
#### 问题现象

点击应用页面按钮或其他内容，等待一段时间后界面才有变化，响应慢。
 
 
[]()[]()
#### 定位过程


- 使用DevEco Studio Profiler的ArkWeb分析模板抓取该网页加载过程的Trace。响应时延类问题需要确定响应起止点。起点是应用收到手指离开屏幕事件时，可以通过查看UserEvents泳道或者应用主线程Trace点DispatchTouchEvent xxx type=1来确定。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/fXy0V0YgRj6C8TjBbeNtQg/zh-cn_image_0000002762129716.png)
 
点击响应时延的终点为应用界面开始变化的时候，由于非连续不稳定的vsync信号不一定导致界面上的渲染行为，取终点为渲染服务render_service连续稳定渲染的第一帧vsync信号，如下图所示，可看到响应时间为875.9ms左右。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/_5lHLA9_RMKRpB2OnaUdgw/zh-cn_image_0000002762289636.png)
 
查看应用主线程运行状态，应用大部分时间处于Sleeping状态，未有持续长时间Running的情况。同时在上图render_service连续稳定渲染的第一帧vsync信号之前仅发现几帧vsync信号，UI绘制过程并没有高负载情况。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/MzeM9zS8Tw-MRPDfU3tXOQ/zh-cn_image_0000002762129742.png)
 
查看该过程CPU上运行的进程信息，发现运行时间较长的为lication:render、NetworkService、Chrome_IOThread，属于Web渲染、网络请求相关的线程，推测加载耗时主要在Web端。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/k-bI2rs7Ti27yzrOpltHWQ/zh-cn_image_0000002762129748.png)
 

- 使用DevTools工具抓取、分析该加载过程的性能，起点为点击操作，终点为界面发生变化的第一帧，如下图中可以看到从点击到页面变化的时间间隔为813ms左右。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/Cpogcds9TOiseZu9CKIKvQ/zh-cn_image_0000002791648545.png)
 
该过程耗时可能包含以下情况：
 

- 网络请求、网络资源下载耗时长：如上图例中，点击操作后应用首先进行安全认证的网络请求，该部分主要耗时集中在发送请求到收到响应部分（106ms）。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/8EUSDoNeQNCJrywO3Z3Y6A/zh-cn_image_0000002762289670.png)
 
然后应用请求loginActivity页面，下载该页面的相关资源，该部分耗时380ms左右，主要耗时为与该页面的连接（134ms）、发送请求到收到响应（96ms），以及页面资源下载（147ms）。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/j4vteUQDTjCKqbJ84Hq8NA/zh-cn_image_0000002791528333.png)
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/iMlYZlK9QcSbSgs0vt3Tsw/zh-cn_image_0000002791648557.png)
 
最后应用请求loading.gif加载中图标资源并显示，该部分耗时169ms。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/z7xDGqEcRT6ZJHbexfcEsw/zh-cn_image_0000002791528353.png)
 

- JS代码运行耗时长：如下图中，网页处理点击事件时，JS代码get函数执行耗时较多（337.34ms），导致响应时间长。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/Nw5KCdsQQHC-0McQGQe6-w/zh-cn_image_0000002791528357.png)
 

 

 
 
[]()[]()
#### 分析结论

导致Web页面点击响应慢的原因可能有：
 

- 网络请求、页面下载资源耗时较长。

- JS代码运行耗时长。

 
 
[]()[]()
#### 修改建议


- [预下载优化](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-web-develop-optimization#section11708113212514)。

- 优化JS代码逻辑。
