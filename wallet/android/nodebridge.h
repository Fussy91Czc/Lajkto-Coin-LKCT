#pragma once
#include <QNetworkAccessManager>
#include <QTcpServer>

class NodeBridge final : public QTcpServer {
public:
    explicit NodeBridge(QObject *parent = nullptr);
    bool start();
    void stop();
private:
    void attach(QTcpSocket *socket);
    QNetworkAccessManager network;
};
