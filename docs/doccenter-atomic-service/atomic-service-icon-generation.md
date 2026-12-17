[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-service-icon-generation)

[]()[]()  
# 生成元服务图标
 

DevEco Studio支持Image Asset功能，帮助开发者生成统一的元服务图标样式。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/9myby6hgSvq1U6P7OYpEhw/note_3.0-zh-cn.png) 

DevEco Studio 5.0.3.800及以上版本支持使用元服务图标生成能力。
 

 

- 在工程中选中模块或文件，右键单击New > Image Asset，进入图标配置页面。


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/nFjy1R4mQ0mj6_49hjx7cA/zh-cn_image_0000002152570048.png)
 



- 在Path中选择本地图片路径。图片尺寸及要求如下：


![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/TUTrVi2xT2yHbq4A_zGntg/zh-cn_image_0000002188008905.png)
 

- 图标格式：.png、.jpeg、.jpg格式的静态图片资源；

- 图标尺寸：1024 x 1024 px （正方形）；

- 图标背景：不透明；

- 质量要求：图标内容需清晰可辨，避免存在模糊、锯齿、拉伸等问题。详见[元服务图标设计规范](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/ux-guidelines-overview-0000001900384976)。

 



- 在预览界面可以配置图标颜色、名称、保存路径等。



- Color：推荐使用的图标颜色。选择不同颜色，右边图标预览区域可查看相应的效果。

- Name：生成的图标名称。

- Res Directory：生成的512px*512px尺寸图标在工程中的保存位置。

- Save to：生成的216px*216px尺寸图标需要指定本地文件夹的保存位置。后续在AppGallery Connect上架元服务时，需使用该图标。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/z-FMQo5TQKKuaNC2PkKCGA/zh-cn_image_0000002188087185.png)
 



- 点击Finish，保存配置并在相应模块目录src > main > resources > base > media路径下生成元服务图标。可在模块级module.json5中的icon字段中配置元服务图标。
