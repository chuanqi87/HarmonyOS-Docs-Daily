[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-146)

[]()[]()  
# 编译报错“Invalid form name 'xxx'.”
 

错误描述
 
卡片名称无效。
 
可能原因
 
在insight_intent.json中配置意图框架时，formName必须是form_config.json中已配置的forms之一。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/BdEqs4FvTMip6NStxGFNnQ/zh-cn_image_0000002654837943.png)
 
解决措施
 
修改insight_intent.json中的 form 配置，确保formName已在form_config.json文件的 forms 中配置。
