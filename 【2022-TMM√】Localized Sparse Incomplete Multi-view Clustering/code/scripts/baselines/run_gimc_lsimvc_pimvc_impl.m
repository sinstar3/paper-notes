function run_gimc_lsimvc_pimvc_impl(out, method_names, parameters, case_ids, do_sentinel)
% 固定 MSRC 掩码执行三份作者代码；标签只在 Python 端评价。
if nargin < 2, method_names={'GIMC_FLSD','LSIMVC','PIMVC'}; end
if nargin < 3, parameters=struct(); end
if nargin < 4, case_ids=[]; end
if nargin < 5, do_sentinel=true; end
root=fileparts(fileparts(fileparts(mfilename('fullpath'))));
maxNumCompThreads(1);
for mid=1:numel(method_names)
    method=method_names{mid};
    source=fullfile(root,'third_party',method);
    addpath(genpath(source));
    if strcmp(method,'LSIMVC'), addpath(fullfile(fileparts(mfilename('fullpath')),'adapters'),'-begin'); end
    files=dir(fullfile(out,'inputs','case_*.mat'));
    for f=1:numel(files)
        item=load(fullfile(files(f).folder,files(f).name));
        case_id=sscanf(files(f).name,'case_%d.mat');
        if ~isempty(case_ids) && ~ismember(case_id,case_ids), continue; end
        target=fullfile(out,sprintf('result_%s_case_%d.mat',method,case_id));
        if exist(target,'file'), continue; end
        available=logical(item.available); order=item.order; X=item.raw_views';
        for v=1:numel(X)
            ids=find(available(:,v));
            X{v}(:,ids)=X{v}(:,ids)./(sqrt(sum(X{v}(:,ids).^2,1))+1e-9);
        end
        status='ok'; message=''; embedding=[]; iterations=0; hidden_sentinel_max_error=NaN; started=tic;
        try
            if strcmp(method,'GIMC_FLSD')
                [embedding,iterations]=run_gimc(X,available,double(item.num_clusters),method_parameters(parameters,method));
            elseif strcmp(method,'LSIMVC')
                [embedding,iterations]=run_lsimvc(X,available,double(item.num_clusters),method_parameters(parameters,method));
            elseif strcmp(method,'PIMVC')
                [embedding,iterations]=run_pimvc(X,available,double(item.num_clusters),method_parameters(parameters,method));
            else
                error('未知方法 %s',method);
            end
            embedding=embedding./max(sqrt(sum(embedding.^2,2)),1e-12);
            if ~isreal(embedding) || any(~isfinite(embedding(:))), error('嵌入含非有限或复数值'); end
            % 仅首张主掩码：把全部未观测特征替换为极端数值；若实现只取观测列，嵌入应完全不变。
            if do_sentinel && case_id==1
                altered=X;
                for v=1:numel(altered), altered{v}(:,~available(:,v))=1e6; end
                if strcmp(method,'GIMC_FLSD')
                    probe=run_gimc(altered,available,double(item.num_clusters),method_parameters(parameters,method));
                elseif strcmp(method,'LSIMVC')
                    probe=run_lsimvc(altered,available,double(item.num_clusters),method_parameters(parameters,method));
                else
                    probe=run_pimvc(altered,available,double(item.num_clusters),method_parameters(parameters,method));
                end
                probe=probe./max(sqrt(sum(probe.^2,2)),1e-12);
                hidden_sentinel_max_error=max(abs(probe(:)-embedding(:)));
            end
        catch err
            status='failed'; message=getReport(err,'extended','hyperlinks','off');
        end
        seconds=toc(started);
        save(target,'method','case_id','status','message','seconds','embedding','iterations','hidden_sentinel_max_error','order');
        fprintf('%s case=%d %s %.2fs\n',method,case_id,status,seconds);
        if ~strcmp(status,'ok'), fprintf('%s\n',message); end
    end
    rmpath(genpath(source));
end
end

function [embedding,iterations]=run_gimc(raw,available,c,p)
if nargin<4, p=struct(); end; lambda1=getparam(p,'lambda1',10); lambda2=getparam(p,'lambda2',1e-5); r=getparam(p,'r',3); k=getparam(p,'k',7); max_iter=getparam(p,'max_iter',120);
views=numel(raw); X=cell(views,1); W=cell(views,1); G=cell(views,1);
for v=1:views
    ids=find(available(:,v)); X{v}=raw{v}(:,ids)';
    % 作者 GIMC_FLSD 的 G 为“观测样本 × 全部样本”；其余两法相反。
    G{v}=zeros(numel(ids),size(available,1)); G{v}(sub2ind(size(G{v}),(1:numel(ids))',ids))=1;
    opts=struct('NeighborMode','KNN','k',k,'WeightMode','Binary');
    graph=full(constructW(X{v},opts)); W{v}=(graph+graph')/2;
end
opts=struct('lambda1',lambda1,'lambda2',lambda2,'r',r,'nnClass',c,'num_view',views,'max_iter',max_iter);
embedding=GIMC_FLSD(X,W,G,opts); iterations=120;
end

function [embedding,iterations]=run_lsimvc(raw,available,c,p)
if nargin<4, p=struct(); end; lambda=getparam(p,'lambda',1); beta=getparam(p,'beta',1e-2); r=getparam(p,'r',2); k=getparam(p,'k',5); max_iter=getparam(p,'max_iter',100);
views=numel(raw); X=cell(views,1); W=cell(views,1); G=cell(views,1);
for v=1:views
    ids=find(available(:,v)); X{v}=raw{v}(:,ids);
    G{v}=zeros(size(available,1),numel(ids)); G{v}(sub2ind(size(G{v}),ids,(1:numel(ids))'))=1;
    options=struct('NeighborMode','KNN','WeightMode','HeatKernel','k',k);
    graph=full(constructW(X{v}',options))+eye(numel(ids)); W{v}=(graph+graph')/2;
end
[consensus,objective]=LSIMVC5cpu_compat(X,W,G,available,c,lambda,beta,r,max_iter);
embedding=consensus'; iterations=numel(objective);
end

function [embedding,iterations]=run_pimvc(raw,available,c,p)
if nargin<4, p=struct(); end; lambda=getparam(p,'lambda',100000); beta=getparam(p,'beta',1); k=getparam(p,'k',3); max_iter=getparam(p,'max_iter',100);
views=numel(raw); X=cell(views,1); G=cell(views,1); St2=cell(views,1); St3=cell(views,1);
sum_graph=zeros(size(available,1)); counts=zeros(size(available,1),1);
for v=1:views
    ids=find(available(:,v)); X{v}=raw{v}(:,ids);
    G{v}=zeros(size(available,1),numel(ids)); G{v}(sub2ind(size(G{v}),ids,(1:numel(ids))'))=1;
    normal=X{v}*X{v}'+lambda*eye(size(X{v},1)); St2{v}=normal^(-.5); St3{v}=St2{v}*X{v}*G{v}';
    opts=struct('NeighborMode','KNN','WeightMode','Binary','k',k);
    graph=full(constructW(X{v}',opts)); graph=(graph+graph')/2;
    full_graph=G{v}*graph*G{v}'; sum_graph=sum_graph+diag(sum(full_graph))-full_graph; counts=counts+available(:,v);
end
inverse=inv(beta*sum_graph+diag(counts));
[latent,objective]=PIMVC(X,inverse,sum_graph,St2,St3,G,available,lambda,beta,max_iter,c);
embedding=latent'; iterations=numel(objective);
end

function value=getparam(p,name,default)
if isfield(p,name), value=p.(name); else, value=default; end
end

function p=method_parameters(all_parameters,method)
if isfield(all_parameters,method), p=all_parameters.(method); else, p=struct(); end
end
