[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-screen-recording)

[]()[]()  
# 录屏
 

在应用开发过程中，可以使用录屏功能录制应用的运行状态，并通过录屏文件向他人展示正在开发的应用的各种功能效果。
 
[]()[]()
#### 使用约束


- 如果设置了锁屏密码，录屏开始前请解锁设备屏幕，并且录屏时需要保持设备的屏幕解锁状态，锁屏会导致录屏应用无法正常拉起或退出。

- 穿戴设备、模拟器不支持录屏。

 
 
[]()[]()
#### 通过DevEco Studio录屏


- 连接真机设备，并在其中运行应用。

- 在DevEco Studio底部切换到Log页签。

- 点击左侧工具栏中![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/cuqkf37uQxKoODgUc8gNkA/zh-cn_image_0000002821743803.png)，即可开始录屏。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/s-Ec0Jl_R7GYMxWroWsi-Q/zh-cn_image_0000002793023860.png)
 



- 录屏时，需要先选择录屏文件的保存路径，开发者可使用默认路径或[设置自定义路径](#section89111791511)。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/ehflIhcTTRqYEh6KP7vf7Q/zh-cn_image_0000002821823811.png)
 



- 路径选择完毕后，点击Start Recording开始录屏。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/bZPEWdqWSo6mRHd0l3bzxw/zh-cn_image_0000002821823813.png)
 



- 录制完操作流程之后，点击Stop Recording结束录屏。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/k2B2i3T_S76RObHh52wt3g/zh-cn_image_0000002821743807.png)
 



- 结束录屏后，录屏文件将会保存到之前选择的路径下，可以选择调用系统播放器播放视频文件或打开文件所在的文件夹。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/dkejAWdaQt2OOOX7KX8zQw/zh-cn_image_0000002792863900.png)
 



 
 
[]()[]()
#### 设置录屏自定义路径


- 点击DevEco Studio底部Log页签，选择HiLog > Settings > Record Screen选项。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/rghoTZRASjKYtmgm5xEVYQ/zh-cn_image_0000002793023866.png)
 



- 在弹出的界面选择自定义路径，当设置好路径并勾选“Use the selected path and auto-generated file name as defaults and don't ask again”选项后，录屏时将自动使用此时设置的路径以及以录屏时的时间戳构造的文件名作为录屏文件的保存地址及文件名。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/HmnvmTISROuG6ZeVmrFCwA/zh-cn_image_0000002821823817.png)
 



 
 
[]()[]()
#### 通过命令行方式录屏

hdc是可以用于调试的命令行工具，通过该工具可以实现录屏功能。更多关于命令行工具hdc的说明请参见[hdc工具使用指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc)。
 

- 启动录屏。


```bash
hdc shell aa start -b com.huawei.hmos.screenrecorder -a com.huawei.hmos.screenrecorder.ServiceExtAbility --ps "CustomizedFileName" "test.mp4"   // 指定录屏文件名称为test.mp4
```
 



- 停止录屏。


```bash
hdc shell aa start -b com.huawei.hmos.screenrecorder -a com.huawei.hmos.screenrecorder.ServiceExtAbility
```
 



- 获取录屏文件位置，记录为{RecordFile}。


```bash
hdc shell mediatool query test.mp4 -u
```
 

- 如果查询的结果中包含uri字段，则返回值第三行对应的录屏文件路径不允许直接下载。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/64C7R514SCKMA9e-1Rqayw/zh-cn_image_0000002821823819.png)
 
需要再执行如下命令，指定该uri，将录屏文件复制到有下载权限的路径中（如/data/local/tmp）。
 
```bash
hdc shell mediatool recv "file://media/Photo/2/VID_1736853237_001/test.mp4" /data/local/tmp
```
 
命令返回值第二行即为录屏文件路径{RecordFile}。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/6gw_NPCvQQipNQb8xu3qIg/zh-cn_image_0000002792863906.png)
 

 

- 如果查询结果不包含uri字段，则返回值第二行即为录屏文件路径{RecordFile}。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/6XmPVbOHTY65FEvPqndGrA/zh-cn_image_0000002793023864.png)
 

 



- 指定上一个步骤中获取到的录屏文件路径{RecordFile}，下载录屏文件到本地。


```bash
hdc file recv {RecordFile} d:\test.mp4
```
