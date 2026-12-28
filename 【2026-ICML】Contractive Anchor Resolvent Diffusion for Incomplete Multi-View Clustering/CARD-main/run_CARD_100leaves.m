root = fileparts(mfilename('fullpath'));
addpath(genpath(root));
data = load(fullfile(root, 'data', '100leaves.mat'));
Xs = data.X; Y = double(data.Y(:)); n = numel(Y); V = numel(Xs); c = numel(unique(Y));
rho = 0.5; folds = cell(1,10); results = zeros(10,10); times = zeros(10,1);
param = struct('lambda',1,'maxIter',10); m = 5*c; neighbor = 5;
for fold=1:10
 rng(fold,'twister'); mask=ones(n,V); missing=randperm(n,round(rho*n));
 for j=1:numel(missing)
  pattern = randi(2^V-2); mask(missing(j),:) = bitget(pattern,1:V);
 end
 folds{fold}=mask; assert(sum(~all(mask,2))==round(rho*n)); assert(all(any(mask,2)));
 rng(10,'twister'); Bs=cell(1,V); start=tic;
 for t=1:V
  x=double(Xs{t}); if size(x,1)~=n, x=x'; end
  x=x(mask(:,t)>0,:); x=zscore(x); x(~isfinite(x))=0;
  [~,anchors]=litekmeans(x,min(m,size(x,1)),'Replicates',10);
  Bs{t}=ConstructBP_pkn(x,anchors,'nNeighbor',neighbor);
 end
 [pred,~]=CARD_Solver_Z(Bs,mask,c,param); results(fold,:)=my_eval_y(pred,Y)'; times(fold)=toc(start);
 fprintf('FOLD %d ACC %.4f NMI %.4f ARI %.4f TIME %.2f\n',fold,results(fold,1),results(fold,2),results(fold,4),times(fold));
 save(fullfile(root,'100leaves_rho05_result.mat'),'results','folds','times','rho','param','m','neighbor');
end
fprintf('MEAN ACC %.4f NMI %.4f ARI %.4f\n',mean(results(:,1)),mean(results(:,2)),mean(results(:,4)));
