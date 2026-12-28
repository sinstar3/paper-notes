function run_gsr_aglsr_impl(out,aglsr_cap,method_ids)
% 固定缺失掩码，作者优化代码与适配输出保持可追溯。
if nargin<2,aglsr_cap=20;end
if nargin<3,method_ids=2;end
root=fileparts(fileparts(fileparts(mfilename('fullpath'))));
maxNumCompThreads(1);
settings=parallel.Settings; settings.Pool.AutoCreate=false;
inputs=load(fullfile(out,'inputs.mat'));
inputs.num_clusters=double(inputs.num_clusters);
gsr=fullfile(root,'third_party','GSRIMC');
aglsr=fullfile(root,'third_party','AGLSR');
params=[.01,.1,1;.01,1,.001;.01,1000,.001];
for method_id=method_ids
    if method_id==1
        addpath(genpath(gsr)); method='GSRIMC'; num_params=3; num_policies=1;
    else
        addpath(genpath(aglsr)); method='AGLSR'; num_params=1; num_policies=2;
    end
    addpath(fullfile(out,'adapters'),'-begin');
    for norm_id=1:2
        if norm_id==1, normalization='matched_l2'; else, normalization='author'; end
        for policy_id=1:num_policies
            if method_id==1, policy='native';
            elseif policy_id==1, policy='zero_features'; else, policy='observed_graph'; end
            for parameter_id=1:num_params
                for case_id=1:numel(inputs.cases)
                    target=fullfile(out,sprintf('result_m%d_n%d_p%d_l%d_c%d.mat',method_id,norm_id,policy_id,parameter_id,case_id));
                    if exist(target,'file'), continue; end
                    item=inputs.cases{case_id}; order=item.order; available=logical(item.available);
                    X=inputs.raw_views';
                    for v=1:numel(X)
                        X{v}=X{v}(:,order);
                        if norm_id==1
                            X{v}=X{v}./(sqrt(sum(X{v}.^2,1))+1e-9);
                        elseif method_id==1
                            X{v}=NormalizeFea(X{v},0);
                        end
                        X{v}(:,~available(:,v))=0;
                    end
                    n=size(available,1); dummy=mod((1:n)'-1,inputs.num_clusters)+1;
                    rng(0); status='ok';message='';predictions=[];curve=[];started=tic;
                    try
                        if method_id==1
                            P=cell(numel(X),1); present=P; missing=P;
                            for v=1:numel(X)
                                present{v}=find(available(:,v));missing{v}=find(~available(:,v));
                                opts=struct('NeighborMode','KNN','k',20,'WeightMode','HeatKernel');
                                P{v}=full(constructW(X{v}(:,present{v})',opts));
                            end
                            iteration_cap=120;
                            [Z,E,S,curve0]=GSRIMC_compat(P,present,missing,params(parameter_id,1),params(parameter_id,2),params(parameter_id,3),2,1.2,iteration_cap);
                            last=find(curve0~=0,1,'last'); if isempty(last),last=1;end
                            curve=curve0(1:last);
                            [~,embedding,graph]=CalMetric(Z,dummy,numel(X),inputs.num_clusters);
                            predictions=zeros(n,20);
                            for cs=0:19
                                rng(cs);predictions(:,cs+1)=kmeans(embedding,inputs.num_clusters,'MaxIter',1000,'Replicates',50,'EmptyAction','singleton');
                            end
                        else
                            iteration_cap=aglsr_cap;
                            [author_result,predictions,curve,S,embedding]=AGLSR_compat(X,norm_id==2,15,dummy,iteration_cap,[1,10000,100],available,policy_id==2);
                            graph=zeros(n);
                            for v=1:numel(S),graph=graph+S{v}/numel(S);end
                        end
                        if any(~isfinite(predictions(:))) || ~isreal(embedding) || any(~isfinite(embedding(:)))
                            error('Reproduction:Nonfinite','Nonfinite predictions or embedding');
                        end
                    catch err
                        status='failed';message=getReport(err,'extended','hyperlinks','off');
                    end
                    seconds=toc(started);
                    save(target,'method','normalization','policy','case_id','parameter_id','order','predictions','curve','status','message','seconds','iteration_cap');
                    if strcmp(status,'ok'),save(target,'graph','embedding','-append');end
                    fprintf('%s norm=%s policy=%s parameter=%d case=%d status=%s seconds=%.2f\n',method,normalization,policy,parameter_id,case_id,status,seconds);
                    if ~strcmp(status,'ok'),fprintf('%s\n',message);end
                end
            end
        end
    end
    if method_id==1,rmpath(genpath(gsr));else,rmpath(genpath(aglsr));end
end
end
