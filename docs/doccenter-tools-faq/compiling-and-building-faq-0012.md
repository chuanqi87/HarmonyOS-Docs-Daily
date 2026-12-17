[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/compiling-and-building-faq-0012)

[]()[]()  
# JDK版本不匹配导致编译失败问题排查
 

Q：通过命令行方式构建HarmonyOS应用或元服务过程中出现构建失败，现象如下图所示。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/5CF6a3TlQjOo-NlyhKS9Ng/zh-cn_image_0000002799531795.png)
 
A：该问题需使用配套的JDK 17版本解决，请根据如下方法进行修正：
 

- 下载并安装JDK 17版本。

- 修改JAVA_HOME环境变量，取值为JDK 17。如果是Linux系统，可参考命令行方式构建服务或应用的[配置JDK](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-command-line-building-app#section195447475220)。
