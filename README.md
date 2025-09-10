
![Logo](https://www.ubibot.de/wp-content/uploads/2022/11/Ubibot_Logo_color.png)

![Logo](https://tse1.mm.bing.net/th/id/OIP.kEtXahlY4euK5D3dm2vkKwHaCG?w=760&h=216&rs=1&pid=ImgDetMain&o=7&rm=3)
# UbiBI


This project consists of integrating Ubibot and Power BI to enable user-friendly data assimilation with the help of Power BI.

## API Reference

#### Get all items

```http
  GET https://webapi.ubibot.com/channels/CHANNEL_ID/summary.json?parameters
```

| Parameter | Type     | Description                |
| :-------- | :------- | :------------------------- |
| `api_key or account_key	` | `string` | **Required**. Specify the API write key or read key of the channel, or the account_key obtained from the web console panel. |

#### Get item

```http
  GET https://webapi.ubibot.com/channels/123/summary?api_key=XXXXXXXXXXXXX
```

#### UBI DOCS

```http
  https://www.ubibot.com/platform-api/2735/get-channel-feed-summaries/
```
