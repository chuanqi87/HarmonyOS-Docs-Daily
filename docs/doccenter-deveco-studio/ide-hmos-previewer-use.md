[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-previewer-use)

[]()[]()  
# 使用多设备预览器
 

[]()[]()
#### 前提条件


- 在2in1设备上查看设置 > 系统中开发者选项是否存在，如果不存在，可在设置 > 具体的设备名称中，连续七次单击软件版本，直到提示“开启开发者选项”，点击确认开启后输入PIN码（如果已设置），设备将自动重启，请等待设备完成重启。

- 在多设备预览器上运行应用/元服务需要根据[配置调试签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-signing)章节，提前对应用/元服务进行签名。

 
 
[]()[]()
#### 快速启动


- 点击鸿蒙电脑DevEco Studio顶部的设备选择框，选择多设备预览器中的设备类型，支持单选或者多选，点击运行![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/Zh9Ths2vQD24AmzQ1La13w/zh-cn_image_0000002798591086.png)或调试按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/yHdNFHS3SrenJ4DG2zS-lg/zh-cn_image_0000002798751000.png)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/NA1_8kecQgG3n9vUjvgB3A/zh-cn_image_0000002827030973.png)
 

- 等待项目编译安装完成后，拉起多设备预览器。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/dRpkM_ePQVu8oNv8HBTrIg/zh-cn_image_0000002827030983.png)
 

- 点击设备栏中的设备图标可以切换设备，滚动鼠标滚轮或使用左右箭头可以在设备过多时进行翻页。点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/8ESp2r6hQ0-VoZFJV10DFA/zh-cn_image_0000002827030977.png)按钮可以查看所有设备详情。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/n7u9r5B6TE6T2P8218Ce2A/zh-cn_image_0000002798591092.png)
 

- 多设备预览器窗口下方为设备操作按键，具体如下。 


 | 
按键
   | 
功能描述
  
  
 | 
返回![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/vNKMV_NnSFGN8cFGppXisQ/zh-cn_image_0000002827030975.png)
   | 
将应用返回至上一页面，直至返回到首页。
  
 
 | 
截屏![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/zPAYk5cvT5KnrDZFb7DM5w/zh-cn_image_0000002798591082.png)
   | 
对拉起的应用进行截图，截屏尺寸与当前选择的设备分辨率一致。
  
 
 | 
折叠展开![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/-SCI4rFBRpWG2VZe5gNxMw/zh-cn_image_0000002827190929.png)
   | 
仅支持折叠设备，切换设备形态至折叠/展开态。
  
 
 | 
预览模式![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/eeRJxhRHQF2CGam56v_Rbw/zh-cn_image_0000002798751012.png)
   | 
切换至预览态，用于实时[查看应用组件树](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-previewer-arkui-inspector)。
  
  
 
 

- 支持使用鼠标操控屏幕、使用键盘输入等，具体参考下文介绍。

 
 
[]()[]()
#### 操控屏幕

当多设备预览器运行时，支持使用鼠标来模拟手指和设备屏幕进行交互。
  


 | 
常用操作
   | 
描述
  
  
 | 
点击
   | 
将鼠标放置屏幕上方，按住鼠标左键，然后释放。
  
 
 | 
长按
   | 
指向屏幕上的一个项目，按下鼠标左键，保持一段时间，然后释放。
  
 
 | 
滑动
   | 
将鼠标放置屏幕上方，按住鼠标左键，在屏幕上轻扫，然后释放。
  
 
 | 
拖拽
   | 
将鼠标放置屏幕中的项目上方，按住鼠标左键，移动项目，然后释放。
  
 
 | 
物理键盘输入
   | 
点击输入框，使用2in1设备的物理键盘进行输入。
  
  
 
 
 
[]()[]()
#### 使用工具栏

工具栏上集成了多设备预览器的各种调试工具和控制选项，以下对各个按键功能作简要说明。
  


 | 
按键
   | 
功能描述
  
  
 | 
更多![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/l2Qo4uUeREGpU3FmKYr26g/zh-cn_image_0000002827190939.png)
   | 
展开更多选项，如报告、设置。
  
 
 | 
报告![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/9nRbHSzHRVatnq7fEon5Kg/zh-cn_image_0000002798751004.png)
   | 
打开Bug报告界面，保存或上传Bug日志信息。
  
 
 | 
设置![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/Ci4prajsSU6u007Eb1wpfg/zh-cn_image_0000002798591094.png)
   | 
设置语言和截屏保存路径。
  
 
 | 
置顶![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/Q2_fRiq3Sz68SGpq35lXBw/zh-cn_image_0000002798591084.png)
   | 
打开或关闭置顶功能，打开时使多设备预览器窗口始终保持在最上层，不会被其他窗口遮挡。
  
  
 
 
当多设备预览器运行出现错误时，可以向我们提交错误信息。打开工具栏的Bug报告界面：
 

- 界面左侧展示了Bug出现时的设备截屏。

- 右侧可以输入再现步骤和上下文信息，勾选是否包含日志或截图。

- 点击保存可以将Bug的相关信息保存至本地。点击发送可以在线提单，提交时，请在附件里上传保存的Bug信息。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/IpHeOJ2IRS2lHH27rLgHtw/zh-cn_image_0000002827190927.png)
 
 
[]()[]()
#### 移动和缩放多设备预览器


- 移动多设备预览器
开发者可以使用鼠标拖动多设备预览器到屏幕的指定位置。
 

- 缩放多设备预览器
如需改变多设备预览器大小，将鼠标悬停到预览器四角的任意一处，当鼠标变成![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/WCkXcR_NTCyzELpY6Coeyg/zh-cn_image_0000002827030979.png)，按住鼠标左键并移动即可缩放多设备预览器。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/AzjzWtkBQuS6OmCZ1Vcmrw/zh-cn_image_0000002798751014.gif)
 

 
 
[]()[]()
#### 自定义设备

除了使用多设备预览器预置的设备之外，也支持自定义设备，具体操作步骤如下。
 

- 点击设备选择框，选择添加自定义预览器。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/2ok-RJYWRGWQCO5hCSkiNg/zh-cn_image_0000002827190943.png)
 

- 设置设备名称，选择设备类型。如果是Phone类型，还支持选择设备子类型。 


 | 
设备子类型
   | 
说明
  
  
 | 
Phone
   | 
直板机
  
 
 | 
Foldable
   | 
双折叠
  
 
 | 
WideFold
   | 
阔折叠
  
 
 | 
TripleFold
   | 
三折叠
  
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/AcFlRSXNSWm1xOvO9zziBw/zh-cn_image_0000002827030987.png)
 

- 设置屏幕尺寸。如果选择预置的机型配置，会自动填充各块屏幕的分辨率和DPI。也可选择Custom手动输入各块屏幕的分辨率和DPI，点击确认完成创建。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/YYCCsDQuTfKNTzSaE54MVQ/zh-cn_image_0000002827190931.png)
 

- 新创建的预览器会显示在设备列表中。如需删除，可点击删除按钮，即可删除该自定义设备。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/aKJd4SuwTqSsz6HjG0Tq-A/zh-cn_image_0000002798751002.png)
