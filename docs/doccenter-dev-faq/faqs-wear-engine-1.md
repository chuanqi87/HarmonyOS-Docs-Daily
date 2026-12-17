[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-wear-engine-1)

[]()[]()  
# 穿戴应用如何获取对应手表侧指纹
 

[]()[]()
#### 问题现象

穿戴应用如何获取对应手表侧指纹，本地调试与正式发布是否有所不同。
 
 
[]()[]()
#### 解决方案


- 正式发布指纹可在[证书、APP ID和Profile](https://developer.huawei.com/consumer/cn/hdc-console/#/home/)查看，其中APP ID为穿戴应用指纹信息。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/fDWWfHRJT0aGjRYGk_KvBQ/zh-cn_image_0000002658854363.png)
 

- 参考[使用AppInfo模块时，如何获取应用身份标识](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wearengine_faq-9)。

- 本地调试所用指纹可使用以下命令获取：hdc shell bm dump -n应用bundleName | grep appIdentifier。
