[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-166)

[]()[]()  
# 编译报错“byteCodeHar not supported when useNormalizedOHMUrl is not true.”
 

错误描述
 
当useNormalizedOHMUrl配置为false时，不支持编译字节码HAR。
 
可能原因
 
当HAR模块的build-profile.json5文件中的byteCodeHar字段配置为true时，工程级build-profile.json5文件中的useNormalizedOHMUrl字段未配置为true。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/OiGyDtXNSxiEvjG7tNGdug/zh-cn_image_0000002654798007.png)
 
解决措施
 
当HAR模块的build-profile.json5文件中byteCodeHar字段配置为true时，工程级build-profile.json5文件中的useNormalizedOHMUrl字段也必须配置为true。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/CtcdtpI5QfOu_p1ZyTJpVw/zh-cn_image_0000002624638558.png)
 
参考链接
 
[strictMode](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hvigor-build-profile-app#section13181758123312)
