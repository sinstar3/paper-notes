function verify_gsr_aglsr_impl(out)
% 数值核验：等价依赖替换、AGLSR 原始优化一致性和标签隔离。
root=fileparts(fileparts(fileparts(mfilename('fullpath'))));
maxNumCompThreads(1);
settings=parallel.Settings;settings.Pool.AutoCreate=false;
loaded=load(fullfile(out,'inputs.mat'));
n=size(loaded.cases{1}.available,1); k=double(loaded.num_clusters);
rng(9); D=randn(n,n,5);
unfold=reshape(permute(D,[3,1,2]),5,[]);
expected=reshape(sqrt(sum(unfold.^2,1)),n,n);
norm_error=max(abs(expected(:)-reshape(sqrt(sum(D.^2,3)),[],1)));
assert(norm_error<1e-12);
addpath(genpath(fullfile(root,'third_party','AGLSR')));
addpath(fullfile(out,'adapters'),'-begin');
X=loaded.raw_views'; a=logical(loaded.cases{1}.available);
for v=1:numel(X),X{v}(:,~a(:,v))=0;end
dummy=mod((1:n)'-1,k)+1;
rng(0); official=AGLSR(X,1,15,dummy,3,[1,10000,100]);
rng(0); [adapted,p1,c1]=AGLSR_compat(X,1,15,dummy,3,[1,10000,100],a,false);
result_error=max(abs(official-adapted));assert(result_error<1e-10);
rng(0); [~,p2,c2]=AGLSR_compat(X,1,15,flipud(dummy),3,[1,10000,100],a,false);
label_independent=isequal(p1,p2)&&max(abs(c1-c2))<1e-10;assert(label_independent);
rng(0); [~,~,~,S]=AGLSR_compat(X,1,15,dummy,3,[1,10000,100],a,true);
hidden_graph_error=0;
for v=1:numel(S)
    hidden=~(a(:,v)*a(:,v)');
    hidden_graph_error=max(hidden_graph_error,max(abs(S{v}(hidden))));
end
assert(hidden_graph_error==0);
rmpath(genpath(fullfile(root,'third_party','AGLSR')));
addpath(genpath(fullfile(root,'third_party','GSRIMC')));
gsr_input_graph_errors=zeros(3,1);
for mask_id=1:3
    full_graph=cell(2,1);
    for perm_id=1:2
        item=loaded.cases{(mask_id-1)*2+perm_id};
        order=double(item.order); a=logical(item.available);
        graphs=zeros(n,n,numel(loaded.raw_views));
        for v=1:numel(loaded.raw_views)
            Xv=loaded.raw_views{v}(:,order);
            Xv=Xv./(sqrt(sum(Xv.^2,1))+1e-9);
            ids=find(a(:,v));opts=struct('NeighborMode','KNN','k',20,'WeightMode','HeatKernel');
            graphs(ids,ids,v)=full(constructW(Xv(:,ids)',opts));
        end
        [~,inverse]=sort(order);full_graph{perm_id}=graphs(inverse,inverse,:);
    end
    difference=full_graph{1}-full_graph{2};
    gsr_input_graph_errors(mask_id)=max(abs(difference(:)));
end
assert(max(gsr_input_graph_errors)<1e-10);
% 单独检查作者张量收缩算子是否满足同步样本置乱等变性。
T=full_graph{1};rng(1002);permutation=randperm(n);[~,inverse]=sort(permutation);
z1=reshape(wshrinkObj(T(:),1,[n,n,5],0,3),n,n,5);
Tp=T(permutation,permutation,:);
z2=reshape(wshrinkObj(Tp(:),1,[n,n,5],0,3),n,n,5);
z2=z2(inverse,inverse,:);
gsr_shrink_relative_error=norm(z1(:)-z2(:))/max(norm(z1(:)),eps);
save(fullfile(out,'verification.mat'),'norm_error','result_error','label_independent','hidden_graph_error','gsr_input_graph_errors','gsr_shrink_relative_error');
fprintf('PASS norm_error=%g original_result_error=%g label_independent=%d hidden_graph_error=%g input_graph_error=%g shrink_relative_error=%g\n',norm_error,result_error,label_independent,hidden_graph_error,max(gsr_input_graph_errors),gsr_shrink_relative_error);
end
