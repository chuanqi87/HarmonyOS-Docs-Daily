[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-arktsdoc-returns)

[]()[]()  
# @returns
 

@returns标签用于记录函数返回值。
 
[]()[]()
#### 语法

@returns [description]
 
 
[]()[]()
#### 示例

```screen
/**
 * Returns the sum of a and b
 * @param a
 * @param b
 * @returns Sum of a and b
 */
export function sum(a: number, b: number): number{
  return a + b;
}
```
