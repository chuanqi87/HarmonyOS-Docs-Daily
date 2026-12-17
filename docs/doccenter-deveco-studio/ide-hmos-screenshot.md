[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-screenshot)

[]()[]()  
# 截屏
 

在调试过程中，可以通过多种方式截取屏幕截图。
 
[]()[]()
#### 通过DevEco Studio截屏


- 连接真机设备。

- 点击鸿蒙电脑DevEco Studio底部![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/Yoqhj8kmSdKTH2EO6hEb_Q/zh-cn_image_0000002792000896.png)图标打开日志面板，选择HiLog。

- 点击左侧工具栏中![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/IU_ORX2-T7GbqOm0eUzujw/zh-cn_image_0000002791840930.png)，选择保存路径后即可截取屏幕截图。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/kd6G0joFSFSBdbVkH2dXvw/zh-cn_image_0000002820720865.png)
 

 
 
[]()[]()
#### 通过命令行方式截屏

hdc是可以用于调试的命令行工具，通过该工具可以实现截屏功能。更多关于命令行工具hdc的说明请参见[hdc工具使用指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc)。
 
 
```bash
hdc shell snapshot_display -f /data/local/tmp/0.jpeg  // -f参数指定图片在设备上的存储路径，如不指定，会在命令执行完成后显示图片默认存储路径。
hdc file recv /data/local/tmp/0.jpeg  // 将图片从设备发送到本地目录，本示例将图片发送到当前执行hdc命令的目录。
```
