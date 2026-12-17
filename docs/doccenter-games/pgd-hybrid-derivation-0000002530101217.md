[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-hybrid-derivation-0000002530101217)

[]()[]()  
# 基于模板Entity进行运行时Entity派生
 

```screen
var singleEntityQuery = world.Query<SampleComponent>
if (singleEntityQuery.HasSingleton<SampleComponent>)
{
    var tempEntity = singleEntityQuery.GetSingleton<SampleComponent>();
    var entity = world.Instantiate(tempEntity);
}
```
