.. index:: ! restore

restore
=======

:说明: ``res[tore]`` 从某个计算节点恢复，继续计算。

:使用方法:

::

    #从 ``00200.sav`` 中恢复计算
    RES 00200.sav 

其中，``00200.sav`` 是ZDEM保存的一个计算节点，可由 :doc:`sav` 命令、 ``SET sav <int>`` 或 :doc:`imple` 的 ``save`` 参数生成。
