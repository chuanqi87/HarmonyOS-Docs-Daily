[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-resdata-0000002807142298)

[]()[]()  
# ResData
 
 


 | 
参数名称
   | 
必选(M)/可选(O)
   | 
类型
   | 
参数说明
  
  
 | 
list
   | 
M
   | 
Array<T>
   | 

- 聚类问题列表，集合中元素为各故障聚类的指标数据([ClusterData](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-clusterdata-0000002807143326#ZH-CN_TOPIC_0000002807143326))。

- 聚类问题详情，集合中元素为单条故障详情([DetailData](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-report-api-data-detaildata-0000002835582983#ZH-CN_TOPIC_0000002835582983))。CRASH / OOM / FREEZE 三类故障均返回该通用字段。

  
 
 | 
totalCount
   | 
M
   | 
Integer
   | 
总条数。
  
 
 | 
pageSize
   | 
M
   | 
Integer
   | 
每页数据量。
  
 
 | 
pageNumber
   | 
M
   | 
Integer
   | 
当前页码。
