clear all;
clear memory
warning off
rng('default')
%% Code of the following paper
% Chen Y, Xiao X, Peng C, et al. Low-rank tensor graph learning for multi-view subspace clustering[J]. 
% IEEE Transactions on Circuits and Systems for Video Technology, 2021, 32(1): 92-104.
%%

Dataname = 'my3sources';
load(Dataname);
num_views = length(X);
for v=1:num_views
   X{v} = X{v}./(repmat(sqrt(sum(X{v}.^2,1)),size(X{v},1),1)+10e-10);
end
 
clear options opts
Rank           = [50,100,num_views]; 
K              = 10;
lambda         = 50;
%% YaleB    K = 5; lambda = 2;
%% ORL      K = 10; lambda = 2;
%% COIL20   K = 5; lambda = 10;
%% BBC4view K = 15; lambda = 50;
%% BBCSport K = 15; lambda = 2;
%% 3Sources K = 10; lambda = 50;

opts.lambda   = lambda;
opts.rho      = 1;
opts.Rank     = Rank;
opts.max_Iter = 100;
opts.tol      = 1e-7;
[Z,Y,S]       = LRTG(X,K, opts);          
rep = 10;         % average over rep runs 
cls_num   = length(unique(gt));
rng('default')
for i = 1:rep
     C = SpectralClustering(S,cls_num);
     [A nmi(i) avgent] = compute_nmi(gt,C);
     acc(i) = Accuracy(C,double(gt));   
     [fscore(i),precision(i),recall(i)] = compute_f(gt,C);
     [ar(i),ri,MI,HI]=RandIndex(gt,C);
 end
fprintf('FGMSC: ACC = %6.4f, NMI = %6.4f, AR = %6.4f, Fscore = %6.4f, Pre = %6.4f, Recall = %6.4f, \r\n',mean(acc),mean(nmi),mean(ar),mean(fscore),mean(precision),mean(recall)); 
