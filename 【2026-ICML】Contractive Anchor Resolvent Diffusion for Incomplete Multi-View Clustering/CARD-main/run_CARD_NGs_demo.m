rng(10,'twister');
root=fileparts(mfilename('fullpath'));
addpath(genpath(root));
d=load('E:\Paper\多视图聚类\multi_datasets\NGs.mat');
y=double(d.truelabel{1}(:)); n=numel(y); v=numel(d.data); mask=rand(n,v)>.5;
missing=find(~any(mask,2)); for i=1:numel(missing), mask(missing(i),randi(v))=1; end
Bs=cell(1,v); k=numel(unique(y));
for t=1:v
 x=double(d.data{t}); if size(x,2)==n, x=x'; end
 x=x(mask(:,t),:); x=zscore(x); x(~isfinite(x))=0;
 [~,anchors]=litekmeans(x,5*k,'Replicates',10);
 Bs{t}=ConstructBP_pkn(x,anchors,'nNeighbor',5);
end
param=struct('lambda',1,'maxIter',10); [pred,Z]=CARD_Solver_Z(Bs,mask,k,param); metrics=my_eval_y(pred,y);
fprintf('RESULT ACC=%f NMI=%f ARI=%f finite=%d\n',metrics(1),metrics(2),metrics(4),all(isfinite(Z(:))));
save(fullfile(root,'NGs_demo_result.mat'),'metrics','pred','mask','param');
