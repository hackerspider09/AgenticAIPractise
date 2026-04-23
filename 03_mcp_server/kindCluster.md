## Create kind cluster
```
kind create cluster --name agent-cluster
```

##  Get cluster
```
kind get clusters
```

## Delete cluster
```
kind delete cluster --name agent-cluster
```


## Use kind cluster by kubectl
```
kubectl config use-context kind-<cluster-name>
kubectl config use-context kind-agent-cluster

```




