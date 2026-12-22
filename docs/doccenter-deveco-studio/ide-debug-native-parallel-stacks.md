[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-native-parallel-stacks)

[]()[]()  
# 堆栈可视化
 

在native调试窗口中，点击Layout Settings![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/Dh1U3aNATF-RKUAKMNfuOw/zh-cn_image_0000002810592134.png)，勾选Parallel Stacks，打开并行栈视图。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/7QZYHV9iRqe1GieTJxtlDw/zh-cn_image_0000002810432140.png)
 
在程序停下时，并行栈视图可以同时展示多个线程的调用栈信息，合并重复调用栈，帮助您更好地理解程序的并发执行情况，以及发现潜在的多线程问题。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/2yUSd6SMTIKvNKmMeauvNQ/zh-cn_image_0000002810592136.png)
 
[]()[]()
#### 调用栈跳转

您可以在视图上对某一个调用栈双击来跳转到对应堆栈，Frames页签中会随之跳转，此时可以查看该堆栈的变量等信息。
 
 
[]()[]()
#### 线程信息查看

在多个线程合并的位置处悬停鼠标，可以显示这些线程的具体信息。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/96znux8CSmCiEUsVhjNLqg/zh-cn_image_0000002838712069.png)
