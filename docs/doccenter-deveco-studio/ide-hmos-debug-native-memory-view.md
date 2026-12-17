[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-debug-native-memory-view)

[]()[]()  
# 查看内存信息
 

在native调试窗口中，点击内存，打开内存查看窗口。
 
[]()[]()
#### 查看指定地址内存

在内存视图中，填写地址、数量、进制，点击地址旁的搜索按钮，或者按回车键，查看对应地址处的内存。
 
返回的数据显示在下面的数据表中，第一列显示地址，0-F每个方框显示一个字节内存数据的十六进制形式，一行显示16个字节的内存数据，最后一列显示每一个字节对应的ASCII值。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/p2ePHisSR9m-A82rn2uI6g/zh-cn_image_0000002791841304.png)
 
支持内存值以十六进制、十进制、二进制展示，下拉框选择Hexadecimal、Decimal或Binary，默认为Hexadecimal。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/uBoETS9ASz2wX8dCd9tfjg/zh-cn_image_0000002792001276.png)
 
 
[]()[]()
#### 内存修改

可以在内存格上双击，输入想要修改的内存来修改对应地址处的内存值。十六进制可以输入1-2位，十进制可以输入1-3位，二进制可以输入1-8位，输入的值转换为十进制数值范围为0-255（一个字节8位）。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/fLVXnDKITuSm2SLLW8LThA/zh-cn_image_0000002820721247.png)
 
修改完之后，ASCII码也会同步刷新。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/pPHzkRwAQM-4nk-_kLn9rA/zh-cn_image_0000002820681239.png)
