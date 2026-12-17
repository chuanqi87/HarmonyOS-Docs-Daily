[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-71)

[]()[]()  
# 如何解决DevEco Studio编译hsp和闭源har包的时候，生成声明文件时emit的耗时过长导致编译慢的问题
 

![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/pOMCzJ7FQYO1zfBHU8TT7g/note_3.0-zh-cn.png) 

注：此方法为临时规避方案，后续将修复该问题，建议仅在阻塞时使用。
 

 
用于减少编译HSP和闭源HAR包时生成声明文件的耗时。
 
修改 ets_checker.js 文件（文件路径：SDK路径\default\base\ets\build-tools\ets-loader\lib\ets_checker.js），编辑 processBuildHap 函数。
 

- 生成 sourceFile，在遍历文件时生成声明文件。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/EwYHpcZ6QRCUKBbLKdyO3Q/zh-cn_image_0000002654797893.png)
 

- 修改 getEmitOutput 函数，将其改为 getFileEmitOutput 函数，以获取声明文件。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/ArX8QtT5SPCrxEBh04s0Kw/zh-cn_image_0000002624638440.png)
