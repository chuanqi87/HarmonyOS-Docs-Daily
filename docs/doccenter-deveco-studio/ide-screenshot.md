[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-screenshot)

[]()[]()  
# 截屏
 

在调试过程中，可以通过多种方式截取屏幕截图。
 
[]()[]()
#### 通过DevEco Studio截屏


- 连接真机设备或模拟器。

- 在DevEco Studio底部切换到Log页签。

- 点击左侧工具栏中![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/DUcdKEbaQuu6zKhfuFRhdw/zh-cn_image_0000002808886869.png)，即可截取屏幕截图。


截图的图片将直接显示在DevEco Studio中。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/BCLfeRvRQp6erAkBJrYUgg/zh-cn_image_0000002808766789.png)
 



- （可选）在图片显示区域右击，选择Copy Path/Reference...可以查看截屏的本地存储路径或者在菜单栏下方查看本地存储路径。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/6QaHIXyEQum8-Is7s5uHUw/zh-cn_image_0000002779407228.png)
 



 
 
[]()[]()
#### 通过命令行方式截屏

hdc是可以用于调试的命令行工具，通过该工具可以实现截屏功能。更多关于命令行工具hdc的说明请参见[hdc工具使用指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc)。
 
```bash
hdc shell snapshot_display -f /data/local/tmp/0.jpeg  // -f参数指定图片在设备上的存储路径，如不指定，会在命令执行完成后显示图片默认存储路径。
hdc file recv /data/local/tmp/0.jpeg  // 将图片从设备发送到本地目录，本示例将图片发送到当前执行hdc命令的目录。
```
