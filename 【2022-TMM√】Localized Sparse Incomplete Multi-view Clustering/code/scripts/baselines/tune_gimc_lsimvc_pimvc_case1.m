function tune_gimc_lsimvc_pimvc_case1(out, only_method)
% 开发掩码 case_1 的确定性网格子集；标签评分由 Python 统一完成。
if nargin<1, error('需要复现实验目录'); end
if nargin<2, only_method=''; end
rng(20261007);
if isempty(only_method) || strcmp(only_method,'GIMC_FLSD'), run_one(out,'GIMC_FLSD',gimc_candidates()); end
if isempty(only_method) || strcmp(only_method,'LSIMVC'), run_one(out,'LSIMVC',lsimvc_candidates()); end
if isempty(only_method) || strcmp(only_method,'PIMVC'), run_one(out,'PIMVC',pimvc_candidates()); end
end

function run_one(out,method,candidates)
target=fullfile(out,sprintf('result_%s_case_1.mat',method));
embeddings=cell(numel(candidates),1); iterations=zeros(numel(candidates),1); seconds=zeros(numel(candidates),1); status=cell(numel(candidates),1);
for i=1:numel(candidates)
    if exist(target,'file'), delete(target); end
    parameters=struct(); parameters.(method)=candidates{i};
    run_gimc_lsimvc_pimvc_impl(out,{method},parameters,1,false);
    item=load(target); embeddings{i}=item.embedding; iterations(i)=item.iterations; seconds(i)=item.seconds; status{i}=item.status;
end
save(fullfile(out,sprintf('tuning_%s_case_1.mat',method)),'method','candidates','embeddings','iterations','seconds','status','-v7');
fprintf('saved %s %d candidates\n',method,numel(candidates));
end

function out=gimc_candidates()
out={}; a=[.01 .1 1 10 100]; b=[0 1e-6 1e-4 1e-2 1]; r=[1.2 2 3 5]; k=[3 5 7 9 11];
for x=a, for y=b, for z=r, for q=k, out{end+1}=struct('lambda1',x,'lambda2',y,'r',z,'k',q,'max_iter',120); end,end,end,end
out=out(randperm(numel(out),60)); out{end+1}=struct('lambda1',10,'lambda2',1e-5,'r',3,'k',7,'max_iter',120);
end

function out=lsimvc_candidates()
out={}; a=[.01 .1 1 10 100]; b=[0 1e-5 1e-3 .1 1]; r=[1.2 1.5 2 3]; k=[3 5 7 9 11];
for x=a, for y=b, for z=r, for q=k, out{end+1}=struct('lambda',x,'beta',y,'r',z,'k',q,'max_iter',100); end,end,end,end
out=out(randperm(numel(out),60)); out{end+1}=struct('lambda',1,'beta',1e-2,'r',2,'k',5,'max_iter',100);
end

function out=pimvc_candidates()
out={}; a=[1 10 100 1000 10000 100000]; b=[.01 .1 1 10 100]; k=[3 5 7 9 11];
for x=a, for y=b, for q=k, out{end+1}=struct('lambda',x,'beta',y,'k',q,'max_iter',100); end,end,end
end
