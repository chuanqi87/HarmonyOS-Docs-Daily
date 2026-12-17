[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-userguide-faq)

[]()[]()  
# 常见问题
 

[]()[]()
#### 批量导入和批量移除so库后，工程同步时提示"Unable to load external compile_commands.json”

问题现象
 
导入外部工程源码后，工程同步过程弹出“无效的JSON”报错。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/DebRnzpeToabt1TPhBQ1nA/zh-cn_image_0000002779406778.png)
 
可能原因
 
compile_commands.json文件内容格式不正确，不是有效的json文件。
 
解决措施
 
检查build_ohos下的compile_commands.json，确保其内容符合JSON数组格式。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/a6kJDi_sT7KQfR4SdFM63Q/zh-cn_image_0000002779566754.png)
