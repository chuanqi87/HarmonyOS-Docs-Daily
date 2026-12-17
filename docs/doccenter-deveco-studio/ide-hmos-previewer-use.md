[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-previewer-use)

[]()[]()  
# 使用多设备预览器
 

[]()[]()
#### 前提条件


- 在2in1设备上查看设置 > 系统中开发者选项是否存在，如果不存在，可在设置 > 具体的设备名称中，连续七次单击软件版本，直到提示“开启开发者选项”，点击确认开启后输入PIN码（如果已设置），设备将自动重启，请等待设备完成重启。

- 在多设备预览器上运行应用/元服务需要根据[配置调试签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-signing)章节，提前对应用/元服务进行签名。

 
 
[]()[]()
#### 快速启动


- 点击鸿蒙电脑DevEco Studio顶部的设备选择框，选择多设备预览器中的设备类型，支持单选或者多选，点击运行![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/3Wn7I2LVQnqb8eRdXa3Ffw/zh-cn_image_0000002820721193.png)或调试按钮![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/9isr55gMQH6wu3kKmg38-A/zh-cn_image_0000002792001212.png)。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/ggWawmR-TbutDG40InXQYw/zh-cn_image_0000002820681179.png)
 

- 等待项目编译安装完成后，拉起多设备预览器。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/U8UvaLixTfWP5Ipjvr3vvA/zh-cn_image_0000002792001220.png)
 

- 点击设备栏中的设备图标可以切换设备，滚动鼠标滚轮或使用左右箭头可以在设备过多时进行翻页。点击右侧![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/vGjoiTOvR5isLDmf0ipEHg/zh-cn_image_0000002820681181.png)按钮可以查看所有设备详情。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/F058OANtSTyfAwAZyFgZlg/zh-cn_image_0000002820721189.png)
 

- 多设备预览器窗口下方为设备操作按键，具体如下。 


 | 
按键
   | 
功能描述
  
  
 | 
返回![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/QDaKftR_TciDENWBh6G9sQ/zh-cn_image_0000002792001214.png)
   | 
将应用返回至上一页面，直至返回到首页。
  
 
 | 
截屏![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/ZI5r7FVATD-l7bYuLKeUKg/zh-cn_image_0000002792001216.png)
   | 
对拉起的应用进行截图，截屏尺寸与当前选择的设备分辨率一致。
  
 
 | 
折叠展开![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/kZepoH1tSQalXVnCRj3t4A/zh-cn_image_0000002820681173.png)
   | 
仅支持折叠设备，切换设备形态至折叠/展开态。
  
 
 | 
预览模式![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/lnsrdOZnS-i7vfcAzoGVnw/zh-cn_image_0000002791841236.png)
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
更多![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/pOD5h6bSRMmd7MUe94A0_A/zh-cn_image_0000002820721183.png)
   | 
展开更多选项，如报告、设置。
  
 
 | 
报告![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/nQWPNbrARxid_kjeGXHViA/zh-cn_image_0000002792001224.png)
   | 
打开Bug报告界面，保存或上传Bug日志信息。
  
 
 | 
设置![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/n6-hRCTkRwuM8XPVrcgd2A/zh-cn_image_0000002820721187.png)
   | 
设置语言和截屏保存路径。
  
 
 | 
置顶![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/0kdREnDSSOe-xybEkoR8ZQ/zh-cn_image_0000002791841254.png)
   | 
打开或关闭置顶功能，打开时使多设备预览器窗口始终保持在最上层，不会被其他窗口遮挡。
  
  
 
 
当多设备预览器运行出现错误时，可以向我们提交错误信息。打开工具栏的Bug报告界面：
 

- 界面左侧展示了Bug出现时的设备截屏。

- 右侧可以输入再现步骤和上下文信息，勾选是否包含日志或截图。

- 点击保存可以将Bug的相关信息保存至本地。点击发送可以在线提单，提交时，请在附件里上传保存的Bug信息。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/TtvXF6VMQbKRIHcr9x3YnQ/zh-cn_image_0000002791841242.png)
 
 
[]()[]()
#### 移动和缩放多设备预览器


- 移动多设备预览器
开发者可以使用鼠标拖动多设备预览器到屏幕的指定位置。
 

- 缩放多设备预览器
如需改变多设备预览器大小，将鼠标悬停到预览器四角的任意一处，当鼠标变成![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/YlrR8qleTAiVkD1PBAXf8A/zh-cn_image_0000002820681187.png)，按住鼠标左键并移动即可缩放多设备预览器。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/V_QGcskyTF6WfmeaPBMlOQ/zh-cn_image_0000002791841238.gif)
 

 
 
[]()[]()
#### 自定义设备

除了使用多设备预览器预置的设备之外，也支持自定义设备，具体操作步骤如下。
 

- 点击设备选择框，选择添加自定义预览器。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/Wl2G-yskSJ-yNPZcv-v5jQ/zh-cn_image_0000002820681183.png)
 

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
  
  
 
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/0tiOFgQVRmqU_EzxKSCPIg/zh-cn_image_0000002791841244.png)
 

- 设置屏幕尺寸。如果选择预置的机型配置，会自动填充各块屏幕的分辨率和DPI。也可选择Custom手动输入各块屏幕的分辨率和DPI，点击确认完成创建。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/ZlGtz75uSMagHmMgfI7AIw/zh-cn_image_0000002820681191.png)
 

- 新创建的预览器会显示在设备列表中。如需删除，可点击删除按钮，即可删除该自定义设备。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/YfICxZreTbSgbxb4Bz2kMw/zh-cn_image_0000002792001228.png)
