function [Con_P,obj] = LSIMVC5cpu_compat(X,W_graph,G,ind_folds,numClust,lambda,beta,para_r,max_iter)
% LSIMVC5gpu_s 的 CPU/double 适配：更新式保持原样，仅删除 gpuArray/single/gather。
% 与作者旧版随机接口及 GIMC_FLSD 共存，避免混用 rng 与 rand('seed',...)。
rand('seed',1); numInst=size(ind_folds,1); alpha=ones(length(X),1); alpha_r=alpha.^para_r;
Piv=cell(1,length(X)); U=cell(1,length(X));
for iv=1:length(X)
    U{iv}=orth(rand(size(X{iv},1),numClust)); Piv{iv}=U{iv}'*X{iv};
end
obj=zeros(1,max_iter);
for iter=1:max_iter
    GDG=zeros(numInst,1); PWG=zeros(numClust,numInst);
    for iv=1:length(X)
        degree=sum(W_graph{iv},2); value=alpha_r(iv)*degree; temp=zeros(numInst,1); temp(ind_folds(:,iv)==1)=value;
        GDG=GDG+temp; PWG=PWG+alpha_r(iv)*Piv{iv}*W_graph{iv}*G{iv}';
    end
    Con_P=PWG*diag(1./max(GDG,1e-8));
    for iv=1:length(X)
        [left,~,right]=svd(X{iv}*Piv{iv}','econ'); U{iv}=left*right';
        degree=lambda*sum(W_graph{iv},1)+1;
        P=(lambda*(Con_P*G{iv})*W_graph{iv}+U{iv}'*X{iv})*diag(1./degree);
        threshold=.5*beta./degree; Piv{iv}=max(0,P-threshold)+min(0,P+threshold);
    end
    error_v=zeros(1,length(X));
    for iv=1:length(X)
        degree=diag(sum(W_graph{iv})); pair=Con_P*G{iv};
        value=trace((Piv{iv}*degree)*Piv{iv}')+trace((pair*degree)*pair')-2*trace(pair*W_graph{iv}*Piv{iv}');
        error_v(iv)=abs(norm(X{iv}-U{iv}*Piv{iv},'fro')^2+lambda*value+beta*sum(abs(Piv{iv}(:))));
    end
    aH=error_v.^(1/(1-para_r)); alpha=aH/sum(aH); alpha_r=alpha.^para_r; obj(iter)=alpha_r*error_v';
    if iter>3 && abs(obj(iter)-obj(iter-1))<1e-6, obj=obj(1:iter); break; end
end
end
