[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-previewer-profile-manager)

[]()[]()  
# Profile Manager
 

由于真机设备型号众多，不同设备型号的屏幕分辨率可能各不相同。因此，在HarmonyOS应用/元服务开发过程中，为了适配多种设备型号，可能需要查看不同设备上的界面显示效果。对此，DevEco Studio的预览器提供了Profile Manager功能，支持开发者自定义预览设备Profile（包含分辨率和语言），从而可以查看HarmonyOS应用/元服务在不同设备上的预览显示效果。当前支持自定义设备分辨率及系统语言。
 
定义设备后，可以在Previewer右上角，单击![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/nn8PUhxYSDeZrJhZO5GFlw/zh-cn_image_0000002808765995.png)按钮，打开Profile Manager，切换预览设备。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/XI3nN-OKRg6S5GGvkeMvzg/zh-cn_image_0000002808886075.png)
 
同时，Profile Manager还支持多设备预览功能，具体请参考[查看多端设备预览效果](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-previewer-multi-profile)。
 
下面以自定义一款Phone设备为例，介绍设备Profile Manager的使用方法。
 

- 在预览器界面，打开Profile Manager界面。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/KjjP8EPWR8eCtqS9uWcE3w/zh-cn_image_0000002808765991.png)
 



- 在Profile Manager界面，单击+ New Profile按钮，添加设备。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/zd_QixwfTpOiInSECcWUZQ/zh-cn_image_0000002808886071.png)
 



- 在Create Profile界面，填写新增设备的信息，如Profile ID（设备型号）、Device type（设备类型）、Resolution（分辨率）和Language and region（语言和区域）等。其中Device type只能选择module.json5中deviceTypes字段已定义的设备。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/3lqA6x1FTJ6cL2_1frjPlA/zh-cn_image_0000002779406438.png)
 



- 设备信息填写完成后，单击OK完成创建。
