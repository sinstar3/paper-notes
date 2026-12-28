function run_gimc_lsimvc_pimvc_tuned(out)
% case_1 标签辅助搜索后冻结的配置；由 run_*_case1.m 的候选结果导出。
p=struct();
p.GIMC_FLSD=struct('lambda1',100,'lambda2',1,'r',3,'k',3,'max_iter',120);
p.LSIMVC=struct('lambda',100,'beta',0,'r',3,'k',5,'max_iter',100);
p.PIMVC=struct('lambda',1,'beta',.1,'k',11,'max_iter',100);
run_gimc_lsimvc_pimvc_impl(out,{'GIMC_FLSD','LSIMVC','PIMVC'},p,[],true);
end
