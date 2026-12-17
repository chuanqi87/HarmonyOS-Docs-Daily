[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scenario-fusion-faq-3)

[]()[]()  
# 剪贴板粘贴框遮挡智能填充选择框
 

现象描述
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/K90KgggJQ4mFFK1mbo0PMg/zh-cn_image_0000002834386381.jpg)
 
解决措施
 
在代码文件中设置.selectionMenuHidden(true)，使剪贴板粘贴框隐藏。
 
```TypeScript
Row() {
  Text('姓名：').textAlign(TextAlign.End).width('25%')
  TextInput().width('75%').contentType(ContentType.PERSON_FULL_NAME).selectionMenuHidden(true)
}
```
