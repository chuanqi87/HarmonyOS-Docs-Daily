[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-native-parallel-stacks)

[]()[]()  
# 堆栈可视化
 

在native调试窗口中，点击Layout Settings![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/XLMHgmkLQmeEx0HFcUh3iw/zh-cn_image_0000002821823051.png)，勾选Parallel Stacks，打开并行栈视图。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/RtQtQ7jySOKeJ7a2tEgfrQ/zh-cn_image_0000002821743049.png)
 
在程序停下时，并行栈视图可以同时展示多个线程的调用栈信息，合并重复调用栈，帮助您更好地理解程序的并发执行情况，以及发现潜在的多线程问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/X7DJ_RLMQSaTT3YmniNpJw/zh-cn_image_0000002821823047.png)
 
[]()[]()
#### 调用栈跳转

您可以在视图上对某一个调用栈双击来跳转到对应堆栈，Frames页签中会随之跳转，此时可以查看该堆栈的变量等信息。
 
 
[]()[]()
#### 线程信息查看

在多个线程合并的位置处悬停鼠标，可以显示这些线程的具体信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/eSsk8SlaQNaK2mO8zNgTaQ/zh-cn_image_0000002793023100.png)
