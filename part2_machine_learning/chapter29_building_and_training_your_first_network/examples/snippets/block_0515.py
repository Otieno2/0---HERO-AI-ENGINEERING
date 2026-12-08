import torch

optimizer = torch.optim.Adam(model.parameters(), lr=0.03)

for epoch in range(300):
    model.train()
    optimizer.zero_grad()                # 1. gradients accumulate (Chapter 28)
    logits = model(X_train_t)            # 2. forward
    loss = loss_fn(logits, y_train_t)    # 3. how wrong
    loss.backward()                      # 4. d(loss)/d(param) for all 337
    optimizer.step()                     # 5. nudge every parameter
