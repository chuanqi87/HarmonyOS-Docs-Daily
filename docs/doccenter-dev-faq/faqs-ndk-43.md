[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ndk-43)

[]()[]()  
# 如何正确地在CMakeLists.txt文件中配置头文件搜索路径
 

请按照以下示例进行配置：
 
例1：
 
目录结构：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/ZD_6m9VRQpKuy1ncEMjpbA/zh-cn_image_0000002654835209.png)
 
CMakeLists.txt配置头文件搜索路径：
 
include_directories(${NATIVERENDER_ROOT_PATH}/include)
 
cpp文件中引用头文件:
 
#include 'test.h'
 
例2：
 
目录结构：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/YQWMO5yyQY2Qf_tiZU7xJg/zh-cn_image_0000002654795275.png)
 
CMakeLists.txt配置头文件搜索路径：
 
include_directories(${NATIVERENDER_ROOT_PATH})
 
cpp文件中引用头文件:
 
#include 'include/test/test.h'
 
例3：
 
目录结构：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/Xg8ZYJ4HQKG4hDhYX4jKtg/zh-cn_image_0000002624635808.png)
 
CMakeLists.txt配置头文件搜索路径：
 
include_directories(${NATIVERENDER_ROOT_PATH}/include)
 
cpp文件中引用头文件:
 
#include 'test/test.h'
 
例4:
 
目录结构：
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/ojYbNuT9RTO-fBNmdoDbnA/zh-cn_image_0000002624475906.png)
 
CMakeLists.txt配置头文件搜索路径:
 
include_directories(${NATIVERENDER_ROOT_PATH}/include/test)
 
cpp文件中引用头文件:
 
#include 'test.h'
