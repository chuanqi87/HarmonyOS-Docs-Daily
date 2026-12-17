[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-16)

[]()[]()  
# 应用/服务的启动界面信息缺失，提示“Schema validate failed”报错
 

问题现象
 
在工程同步或编译构建时，出现“Schema validate failed”的错误提示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/AoxDriVkRg-9VVoYWIuxEA/zh-cn_image_0000002654837795.png)
 
解决措施
 
在开发应用/服务时，创建工程后，默认设置了启动界面信息。如果开发者误删其中某个字段，将导致报错。下面以重新设置启动界面信息为例，为提高冷启动性能，可以通过以下方式设置启动界面的图标和背景颜色。
 

- 在模块的resources > base > element目录下，右键点击并选择New > Element Resource File来创建资源文件。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/BHl-EnW1Q-ubLntW2m3gdA/zh-cn_image_0000002624478484.png)
 



- []()[]()在弹出的对话框中，开发者可以自定义“File name”，例如 color；“Root element”请选择 color。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/qML8wroZRcqMyl9jhbofug/zh-cn_image_0000002654797845.png)
 
创建完成后，color.json文件如下图所示：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/Nlu2p0RUR8-2TQE96wKgkQ/zh-cn_image_0000002624638390.png)
 



- 将[2](#zh-cn_topic_0000001233028585_li124901748185712)创建的color.json文件拷贝至模块的ohosTest > resources > base > element目录下。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/_zU0Sn8gTCaBKGmOpldgvA/zh-cn_image_0000002654837797.png)
 



- 在模块的src > main > module.json5文件的abilities数组中，添加startWindowIcon和startWindowBackground字段。若缺少任一字段，将出现ERROR: Schema validate failed报错。startWindowIcon字段索引模块下resources > base > media中的图标资源，startWindowBackground字段索引resources > base > element > color.json中的颜色。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/dlVlcoQkTia7YT8XDzKavQ/zh-cn_image_0000002624478486.png)
 



- 在src > ohosTest > module.json5文件的abilities数组中，添加startWindowIcon和startWindowBackground字段。其中，startWindowIcon字段引用模块ohosTest下 resources > base > media中的图标资源，startWindowBackground字段引用 resources > base > element > color.json中的颜色。
