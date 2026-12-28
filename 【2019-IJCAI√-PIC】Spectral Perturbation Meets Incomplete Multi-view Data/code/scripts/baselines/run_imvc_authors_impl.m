function run_imvc_authors_impl()
root = fileparts(fileparts(fileparts(mfilename('fullpath'))));
runs=dir(fullfile(root,'reproduction','imvc_author_comparison','*')); runs=runs([runs.isdir]); runs=runs(~ismember({runs.name},{'.','..'})); [~,i]=max([runs.datenum]); out=fullfile(root,'reproduction','imvc_author_comparison',runs(i).name);
maxNumCompThreads(1);
sgcdir = root;
picdir = root;
addpath(genpath(sgcdir)); addpath(genpath(picdir));
for caseid = 0:9
    loaded = load(fullfile(out,sprintf('case_%d.mat',caseid)));
    for normalization = 1:2
        data = loaded.data; index = loaded.index;
        for v=1:length(data)
            ids=index{v}; X=data{v}(:,ids);
            if normalization==1
                X=X./(sqrt(sum(X.^2,1))+1e-9);
            else
                scale=std(X,0,1); scale(scale==0)=eps;
                X=(X-mean(X,1))./scale;
            end
            data{v}(:,ids)=X;
        end
        for method=2
            target=fullfile(out,sprintf('case_%d_norm_%d_method_%d.mat',caseid,normalization,method));
            if method==1 && exist(target,'file'), continue; end
            rng(0); status='ok'; message=''; embedding=[]; weights=[];
            tic;
            try
                if method==1
                    [L,V,Q]=Initialization(data,index,7,15);
                    Para=struct('maxIter',5,'numView',5,'nCluster',7,'m',3,'k',15,'alpha',5,'lambda',1);
                    [author_labels,A,Q,L,U,V]=SGC(data,index,L,V,Q,Para);
                    embedding=V;
                else
                    W=cell(1,5); D=cell(1,5);
                    for v=1:5, W{v}=constructS_PNG(data{v},15,0); end
                    S=SCompletion(W,index,1);
                    for v=1:5, D{v}=diag(sum(S{v},2)); end
                    opts=struct('beta',0.1);
                    [author_labels,weights,theta]=PIC_compat_impl(S,D,7,5,opts);
                    Lstar=zeros(size(S{1}));
                    for v=1:5
                        invd=1./sqrt(diag(D{v})); invd(isinf(invd))=0;
                        Lstar=Lstar+weights(v)*(invd.*S{v}.*invd');
                    end
                    [VV,~,~]=svd(Lstar); embedding=VV(:,1:7);
                end
                embedding=embedding./max(sqrt(sum(embedding.^2,2)),1e-10);
                if ~isreal(embedding) || any(~isfinite(embedding(:)))
                    error('Comparison:InvalidEmbedding','Nonfinite or complex embedding');
                end
            catch err
                status='failed';message=err.message;author_labels=[];
            end
            seconds=toc;
            save(fullfile(out,sprintf('case_%d_norm_%d_method_%d.mat',caseid,normalization,method)),...
                'embedding','author_labels','weights','status','message','seconds');
            fprintf('case=%d normalization=%d method=%d status=%s seconds=%.2f %s\n',caseid,normalization,method,status,seconds,message);
        end
    end
end
end


