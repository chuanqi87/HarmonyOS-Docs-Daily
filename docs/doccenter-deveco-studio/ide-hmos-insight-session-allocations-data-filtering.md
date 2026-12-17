[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-insight-session-allocations-data-filtering)

[]()[]()  
# 内存分析数据筛选
 

Allocation分析过程中提供多种数据筛选方式，方便开发者缩小分析范围，更精确地定位问题所在。
 
[]()[]()
#### 通过内存状态筛选

在Allocation分析过程中，对Native Allocation泳道的内存状态信息进行过滤，便于开发者定位内存问题。
 
在Native Allocation泳道的Statistics区域左上方的下拉框中，可以选择过滤内存状态：
 

- All Allocations：详情区域展示当前框选时间段内的所有内存分配信息。

- Created & Existing：详情区域展示当前框选时间段内分配未释放的内存。

- Created & Released：详情区域展示当前框选时间段内分配已释放的内存。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/fPgNzs69S_y59sK4l3urnQ/zh-cn_image_0000002827031257.png)
 
 
[]()[]()
#### 通过统计方式筛选

在Native Allocation泳道的Statistics页签中，可以打开Native Size选择统计方式以过滤统计数据：
 

- Native Size：详情区域按照对象的原生内存进行展示。

- Native Library：详情区域按照对象的so库进行展示。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/88nW6gczRGyc7XNGC8FQLg/zh-cn_image_0000002798591364.png)
 
 
[]()[]()
#### 通过搜索筛选

在Native Allocation泳道的页签中， 根据界面提示信息输入需要搜索的项目，可定位到相关内容位置，使用搜索框的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/tNh687i4QAqaqB_azdmiZw/zh-cn_image_0000002798751284.png)按钮可依次显示搜索结果的详细内容。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/YofiwdPaQfqMWBfd313VWg/zh-cn_image_0000002827191209.png)
 
 
[]()[]()
#### 筛选内存分配堆栈

在Native Allocation泳道的Call Trees页签中，可以通过Call Trees和约束条件选择框来筛选和过滤内存分配栈。
 
Call Trees选择框包含两种过滤条件：
 

- 按分配大小分离：在内存分配栈完全相同的情况下，会按照每次分配栈申请的内存大小将栈分开；

- 隐藏系统堆栈：隐藏内存分配栈中的系统堆栈。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/hION9aMOQWury5_zjTf14w/zh-cn_image_0000002827031261.png)
 
约束条件选择框也包含了两种过滤条件：
 

- Count：根据指定的内存申请次数过滤内存分配栈信息；

- Bytes：根据指定的内存申请大小过滤内存分配栈信息。

 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/1gn-rmLbSd2xZfX9v17zrA/zh-cn_image_0000002798751282.png)
 
在Call Trees页签的More区域，单击Heaviest Stack旁的隐藏按钮可以单独控制是否显示More区域最大内存分配栈中的系统堆栈。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/C7XdNfGQT4mXb_s7O5dxxA/zh-cn_image_0000002798591366.png)
 
在Call Trees页签，可以通过右上角的火焰图切换到火焰图视图。
 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/7-dssdunQwqA6p_wvrGF9A/zh-cn_image_0000002798591368.png)
